
from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_tools import (
    check_today_schedule,
    create_calendar_event
)

import ast
import operator
import sqlite3
import sys
from pathlib import Path

from langchain_core.tools import tool
from langchain_core.messages import ToolMessage
from langchain_ollama import ChatOllama


# --------------------------------------------------
# 1. Connect to Lab Sheet 05 RAG system
# --------------------------------------------------

LAB5_PATH = Path(__file__).resolve().parent.parent / "Lab_Sheet_05_RAG"
sys.path.insert(0, str(LAB5_PATH))

import sys
from pathlib import Path

# Add the Lab Sheet 05 RAG folder to Python's module search path
lab05_path = (
    Path(__file__).resolve().parent.parent
    / "Lab_Sheet_05_RAG"
    / "basic-rag"
)

sys.path.insert(0, str(lab05_path))

from rag_pipeline import create_rag_components, ask_question
vector_database, rag_llm = create_rag_components()


# --------------------------------------------------
# 2. Connect to Part B memory database
# --------------------------------------------------

DB_PATH = Path(__file__).resolve().parent / "agent_memory.db"


# --------------------------------------------------
# 3. Calculator Tool
# --------------------------------------------------

allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def safe_calculate(node):

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
        left = safe_calculate(node.left)
        right = safe_calculate(node.right)

        return allowed_operators[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
        return allowed_operators[type(node.op)](safe_calculate(node.operand))

    raise ValueError("Unsupported mathematical expression")


@tool
def calculator_tool(expression: str) -> str:
    """Calculate a mathematical expression such as 25 * 4 + 10."""

    try:
        tree = ast.parse(expression, mode="eval")
        result = safe_calculate(tree.body)

        return f"Calculation result: {result}"

    except Exception as e:
        return f"Calculation error: {e}"


# --------------------------------------------------
# 4. Memory Search Tool
# --------------------------------------------------

@tool
def memory_search_tool(query: str) -> str:
    """Search previously saved user information in the SQLite memory database."""

    try:
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()

        cursor.execute("""
            SELECT information
            FROM memories
            WHERE information LIKE ?
            ORDER BY id DESC
            LIMIT 5
        """, (f"%{query}%",))

        results = cursor.fetchall()
        connection.close()

        if results:
            return "\n".join(row[0] for row in results)

        return "No matching information found in memory."

    except Exception as e:
        return f"Memory search error: {e}"


# --------------------------------------------------
# 5. RAG Search Tool
# --------------------------------------------------

@tool
def rag_search_tool(question: str) -> str:
    """Search the university PDF knowledge base and answer questions using relevant document content."""

    try:
        answer = ask_question(
            question,
            vector_database,
            rag_llm
        )

        return answer

    except Exception as e:
        return f"RAG search error: {e}"


# --------------------------------------------------
# Google Calendar Tools
# --------------------------------------------------

@tool
def check_today_schedule_tool() -> str:
    """Check and retrieve today's events from Google Calendar."""

    return check_today_schedule()


@tool
def create_calendar_event_tool(
    title: str,
    start_time: str,
    end_time: str
) -> str:
    """
    Create a Google Calendar event.
    Use ISO date and time format.
    """

    return create_calendar_event(title, start_time, end_time)


# --------------------------------------------------
# 6. Register the tools
# --------------------------------------------------

tools = [
    calculator_tool,
    memory_search_tool,
    rag_search_tool,
    check_today_schedule_tool,
    create_calendar_event_tool
]

tools_by_name = {
    tool.name: tool for tool in tools
}

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

llm_with_tools = llm.bind_tools(tools)


# --------------------------------------------------
# 7. Agent Execution Loop
# --------------------------------------------------

def run_agent(question):

    question_lower = question.lower()

    # Route university document questions to RAG
    rag_keywords = [
        "handbook",
        "ugc",
        "university degree",
        "computing degree",
        "university document",
        "according to the document"
    ]

    if any(keyword in question_lower for keyword in rag_keywords):

        print("[Using RAG Search Tool]")

        return rag_search_tool.invoke({
            "question": question
        })

    # Route personal memory questions to Memory Search
    memory_keywords = [
        "my name",
        "remember me",
        "what do you know about me",
        "my information"
    ]

    if any(keyword in question_lower for keyword in memory_keywords):

        print("[Using Memory Search Tool]")

        query = "name" if "name" in question_lower else question

        return memory_search_tool.invoke({
            "query": query
        })

    # Route today's calendar schedule questions directly
    schedule_keywords = [
        "what is scheduled",
        "what's scheduled",
        "show my calendar",
        "check my calendar",
        "today's schedule",
        "today schedule"
    ]

    if (
        any(keyword in question_lower for keyword in schedule_keywords)
        and "create" not in question_lower
    ):

        print("[Using Google Calendar Schedule Tool]")

        return check_today_schedule_tool.invoke({})

    # System instructions for the AI agent
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful university AI assistant. "
                "Use calculator_tool for calculations. "
                "Use memory_search_tool for saved information. "
                "Use rag_search_tool for university questions. "
                "Use check_today_schedule_tool for calendar schedules. "
                "Use create_calendar_event_tool to create calendar events. "
                f"Today's actual date is {datetime.now(ZoneInfo('Asia/Colombo')).strftime('%Y-%m-%d')}. "
                "Tomorrow means the day after today's actual date. "
                "Never invent or use an old date. "
                "Use ISO format YYYY-MM-DDTHH:MM:SS for event times. "
                "Always ask the user for confirmation before creating an event. "
                "After successful creation, clearly tell the user the event was created. "
                "Never ask whether an already-created event should be made public. "
                "Never claim an event was created unless the calendar tool confirms success."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    # Agent execution loop
    while True:

        response = llm_with_tools.invoke(messages)

        if not response.tool_calls:
            return response.content

        messages.append(response)

        for tool_call in response.tool_calls:

            selected_tool = tools_by_name[tool_call["name"]]
            args = tool_call["args"]

            # Correct occasional memory argument mismatch
            if selected_tool.name == "memory_search_tool":

                if "query" not in args and "question" in args:
                    args["query"] = args.pop("question")

            # Calendar event creation requires confirmation
            if selected_tool.name == "create_calendar_event_tool":

                print("\nEvent details:")
                print("Title:", args.get("title"))
                print("Start:", args.get("start_time"))
                print("End:", args.get("end_time"))

                confirmation = input(
                    "\nDo you want to create this event? (yes/no): "
                )

                if confirmation.lower().strip() == "yes":

                    result = selected_tool.invoke(args)

                    print("\n" + str(result))

                    return str(result)

                else:

                    print("\nEvent creation cancelled.")

                    return "The event was not created. No changes were made to your calendar."

            else:

                # Execute all other tools normally
                result = selected_tool.invoke(args)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )


# --------------------------------------------------
# 8. Run the University AI Agent
# --------------------------------------------------

if __name__ == "__main__":

    print("\nUniversity AI Agent is ready!")

    print(
        "Available tools: Calculator, Memory Search, "
        "RAG Search, Calendar Schedule, Calendar Event Creation"
    )

    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower().strip() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        if not user_input.strip():
            continue

        answer = run_agent(user_input)

        print("\nAgent:", answer)
        print("\n" + "-" * 60)
