
# ==========================================
# LAB SHEET 06 - PART A
# Building a Calculator AI Agent
# ==========================================

# Step 1: Import required libraries

import pyautogui
import pygetwindow as gw
import time
import ast
import operator
import os
import platform
import psutil

from datetime import datetime
from langchain_core.messages import ToolMessage
from langchain_ollama import ChatOllama
from langchain.tools import tool


# Step 2: Initialize the Ollama LLM

llm = ChatOllama(
    model="llama3.2:3b",
    base_url="http://localhost:11434",
    temperature=0
)

print("Ollama LLM initialized successfully!")


# Step 5: Create Calculator Tool

@tool
def calculator_tool(expression: str) -> str:
    """
    Performs mathematical calculations using the Windows Calculator.
    Accepts mathematical expressions such as 25*4 or 100/5.
    """

    try:
        # Validate and calculate the expression safely
        operations = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod,
            ast.FloorDiv: operator.floordiv
        }

        def calculate(node):
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
                return node.value

            elif isinstance(node, ast.BinOp) and type(node.op) in operations:
                return operations[type(node.op)](
                    calculate(node.left),
                    calculate(node.right)
                )

            elif isinstance(node, ast.UnaryOp):
                if isinstance(node.op, ast.USub):
                    return -calculate(node.operand)
                elif isinstance(node.op, ast.UAdd):
                    return calculate(node.operand)

            raise ValueError("Invalid mathematical expression")

        result = calculate(ast.parse(expression, mode="eval").body)

        # Open Windows Calculator
        pyautogui.hotkey('win', 'r')
        time.sleep(1)
        pyautogui.write('calc', interval=0.1)
        pyautogui.press('enter')
        time.sleep(2)

        # Enter the expression into Calculator
        pyautogui.write(expression, interval=0.1)
        pyautogui.press('enter')

        return f"Calculation completed! {expression} = {result}"

    except Exception as e:
        return f"Calculator error: {str(e)}"
    # ==========================================
# MULTIPLE TOOLS - DATE AND TIME TOOL
# ==========================================

@tool
def date_time_tool() -> str:
    """
    Returns the current date and time.
    """

    current_datetime = datetime.now()

    return current_datetime.strftime(
        "Current date: %Y-%m-%d\nCurrent time: %H:%M:%S"
    )
# ==========================================
# NOTEPAD TOOL
# ==========================================

@tool
def notepad_tool(text: str) -> str:
    """
    Opens Windows Notepad and writes the given text.
    """
    print("Text received by Notepad tool:", repr(text))

    import subprocess
    import pyautogui
    import time

    subprocess.Popen("notepad.exe")
    time.sleep(2)

    pyautogui.write(text, interval=0.05)

    return "Notepad opened and text written successfully!"
# Step 6: Register tool with LLM

# Register all available tools

@tool
def file_search_tool(directory: str, extension: str = ".pdf") -> str:
    """Search for files with a given extension in a directory."""
    if not os.path.isdir(directory):
        return f"Directory not found: {directory}"

    matches = []

    for root, dirs, files in os.walk(directory):
        for filename in files:
            if filename.lower().endswith(extension.lower()):
                matches.append(os.path.join(root, filename))

    if not matches:
        return f"No {extension} files found in {directory}"

    return "\n".join(matches)


@tool
def file_creation_tool(directory: str, filename: str, content: str) -> str:
    """Create a text file with the provided content."""
    os.makedirs(directory, exist_ok=True)

    # Keep the filename inside the specified directory
    filename = os.path.basename(filename)
    file_path = os.path.join(directory, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    return f"File created successfully: {file_path}"


@tool
def system_information_tool() -> str:
    """Retrieve operating system, processor and memory information."""
    system = platform.system()
    version = platform.version()
    processor = platform.processor()

    memory = psutil.virtual_memory()
    total_ram = round(memory.total / (1024 ** 3), 2)
    available_ram = round(memory.available / (1024 ** 3), 2)

    return (
        f"Operating System: {system}\n"
        f"OS Version: {version}\n"
        f"Processor: {processor}\n"
        f"Total RAM: {total_ram} GB\n"
        f"Available RAM: {available_ram} GB"
    )

tools = [
    calculator_tool,
    date_time_tool,
    notepad_tool,
    file_search_tool,
    file_creation_tool,
    system_information_tool
]

llm_with_tools = llm.bind_tools(tools)

# Create a dictionary to identify tools by name
tool_map = {t.name: t for t in tools}

print("Tools registered successfully!")

# Step 7: Implement the Agent Execution Loop

def run_agent(user_input):

    messages = [
        {"role": "user", "content": user_input}
    ]

    # Get response from LLM
    response = llm_with_tools.invoke(messages)

    # Check whether LLM wants to use a tool
    while response.tool_calls:

        messages.append(response)

        for tool_call in response.tool_calls:

            selected_tool = tool_map[tool_call["name"]]

            # Execute the calculator tool
            result = selected_tool.invoke(tool_call["args"])

            print("Tool Output:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

        # Get final response from LLM
        response = llm_with_tools.invoke(messages)

    return response.content


# Step 8: Run and Test the Agent

if __name__ == "__main__":

    print("\nCalculator AI Agent is ready!")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Agent stopped.")
            break

        answer = run_agent(user_input)

        print("\nAgent:", answer)
       