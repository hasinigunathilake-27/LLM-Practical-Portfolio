
import sqlite3
import ast
import operator
import re
from datetime import datetime

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage


# 1. Create SQLite database
def create_database():
    connection = sqlite3.connect("agent_memory.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            information TEXT NOT NULL,
            created_at TEXT
        )
    """)

    connection.commit()
    connection.close()


# 2. Save information to memory
@tool
def save_memory(information: str):
    """Save useful information provided by the user into long-term memory."""

    connection = sqlite3.connect("agent_memory.db")

    connection.execute(
        "INSERT INTO memories (information, created_at) VALUES (?, ?)",
        (information, datetime.now().isoformat())
    )

    connection.commit()
    connection.close()

    return f"Saved to memory: {information}"


# 3. Search previously saved information
@tool
def memory_search_tool(query: str):
    """Search SQLite memory for information related to the user's query."""

    connection = sqlite3.connect("agent_memory.db")

    results = connection.execute(
        "SELECT information FROM memories WHERE information LIKE ?",
        (f"%{query}%",)
    ).fetchall()

    connection.close()

    if results:
        return "\n".join([item[0] for item in results])

    return "No matching information found in memory."


# 4. Calculator tool
@tool
def calculator_tool(expression: str):
    """Perform mathematical calculations."""

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def calculate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            left = calculate(node.left)
            right = calculate(node.right)
            return allowed_operators[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = calculate(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value

        raise ValueError("Unsupported mathematical expression")

    try:
        tree = ast.parse(expression, mode="eval")
        result = calculate(tree.body)
        return f"Result: {result}"

    except Exception as error:
        return f"Calculation error: {error}"


# 5. Initialize the LLM
llm = ChatOllama(
    model="llama3.2:3b",
    base_url="http://localhost:11434",
    temperature=0
)


# 6. Register tools
tools = [
    calculator_tool,
    save_memory,
    memory_search_tool
]

llm_with_tools = llm.bind_tools(tools)

tool_map = {tool.name: tool for tool in tools}


# 7. Agent execution loop

def run_agent(user_input):

    # Detect when the user shares their name
    name_match = re.search(
        r"\bmy name is\s+([A-Za-z][A-Za-z .'-]*)",
        user_input,
        re.IGNORECASE
    )

    if name_match:
        name = name_match.group(1).strip().rstrip(" .!?")

        result = save_memory.invoke({
            "information": f"User's name is {name}"
        })

        print("Tool Output:", result)
        return f"Nice to meet you, {name}!"

    # Detect when the user asks for their name
    if re.search(r"\b(what is|what's|tell me)\s+my name\b",
                 user_input, re.IGNORECASE):

        connection = sqlite3.connect("agent_memory.db")

        result = connection.execute(
            """
            SELECT information
            FROM memories
            WHERE information LIKE ?
            ORDER BY id DESC
            LIMIT 1
            """,
            ("%User's name is %",)
        ).fetchone()

        connection.close()

        if result:
            name = result[0].replace("User's name is ", "", 1)
            return f"Your name is {name}."

        return "I don't have your name saved in my memory yet."

    # Normal AI agent operation for other requests
    messages = [
        (
            "system",
            """You are an AI assistant with long-term memory.

            Use calculator_tool for mathematical calculations.
            Use memory_search_tool to retrieve stored information.
            Use save_memory to store useful information.
            Never invent information.
            """
        ),
        ("human", user_input)
    ]

    while True:

        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            return response.content

        for tool_call in response.tool_calls:

            selected_tool = tool_map[tool_call["name"]]
            result = selected_tool.invoke(tool_call["args"])

            print("Tool Output:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

# 8. Run the agent
create_database()

print("Memory AI Agent is ready!")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Agent stopped.")
        break

    answer = run_agent(user_input)

    print("Agent:", answer)
