# Lab Sheet 06 – Building a Tool-Using AI Agent with Ollama

## 1. Laboratory Session

**Module:** PUSL 3205 – Large Language Models and Generative AI  
**Laboratory:** Lab Sheet 06  
**Title:** Building a Tool-Using AI Agent with Ollama

## 2. Objective

The objective of this practical was to develop a tool-using AI agent using Ollama and LangChain. The practical explored how a Large Language Model (LLM) can interact with external tools to perform tasks beyond generating text.

The implementation was extended through four parts:

- Part A: Building a calculator agent and expanding it with multiple tools.
- Part B: Giving the AI agent memory using SQLite.
- Part C: Integrating Retrieval-Augmented Generation (RAG) into the agent.
- Part D: Integrating Google Calendar to retrieve schedules and create calendar events.

## 3. Tasks and Implementation

### Part A – Building a Calculator Agent

The first part focused on creating an AI agent using the locally hosted `llama3.2:3b` model through Ollama.

**Tools and libraries used:**

- Ollama – to run the local language model.
- LangChain – to create and manage tools and connect them to the LLM.
- `langchain-ollama` – to integrate Ollama with LangChain.
- PyAutoGUI – to interact with Windows applications.
- PyGetWindow – to work with application windows.

The calculator tool was implemented to perform mathematical calculations. The tool was registered with the LLM so that the agent could identify when a calculation was required and invoke the appropriate tool.

An agent execution loop was implemented to receive user queries, process tool calls and return results.

#### Expanding the agent with multiple tools

The agent was extended with additional tools to perform different operating-system tasks:

| Tool | Function |
|---|---|
| Calculator | Performs mathematical calculations. |
| Date and Time | Retrieves the current date and time. |
| Notepad | Opens Windows Notepad and writes user-provided text. |
| File Search | Searches for files by name or extension in a specified directory. |
| File Creation | Creates a text file with user-provided content. |
| System Information | Retrieves operating system, processor and memory information. |

The tools were tested using the six activities provided in the laboratory sheet.

### Part B – Giving the AI Agent Memory

The second part focused on enabling the agent to remember information from previous interactions.

SQLite was used as the database for storing and retrieving information. A memory search tool was created and connected to the agent.

The memory functionality was tested by providing the agent with a name and then asking it to retrieve that information in a subsequent interaction.

For example:

- User: My name is Alex.
- User: What is my name?
- Agent: The stored information was retrieved, identifying the user's name as Alex.

This demonstrated how persistent memory can help an AI agent maintain useful information across interactions.

### Part C – RAG-Powered AI Agent

The third part extended the agent by integrating Retrieval-Augmented Generation (RAG).

The RAG implementation developed in Lab Sheet 05 was reused to connect the agent to a university knowledge base.

The agent was provided with three main tools:

| Tool | Function |
|---|---|
| Calculator Tool | Performs mathematical calculations. |
| Memory Search Tool | Retrieves previously stored user information. |
| RAG Search Tool | Retrieves relevant information from the university knowledge base. |

The RAG pipeline used ChromaDB as the vector database and Ollama embeddings to represent the document content for similarity-based retrieval.

The existing Lab Sheet 05 ChromaDB database, containing 40 document chunks, was reused. The database path was configured to connect the agent to the existing knowledge base.

When a user submits a question about the university documents, relevant document sections are retrieved and passed to the language model to generate an answer based on the available context.

This integration allowed the agent to handle mathematical queries, retrieve stored information and answer questions using the university knowledge base.

### Part D – Integrating Google Calendar

The final part focused on extending the AI agent with Google Calendar functionality.

#### Google Calendar API configuration

The Google Calendar API was enabled through Google Cloud. OAuth credentials were configured to allow the Python application to access the user's Google Calendar.

The required Google API libraries were installed:

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

OAuth authentication was implemented in `calendar_tools.py`. After successful authentication, the application generated a local token file to maintain the authorised connection.

#### Calendar tools

Two calendar tools were implemented:

**1. Check Today's Schedule**

This tool retrieves the events scheduled for the current day from the user's primary Google Calendar. The implementation uses the `Asia/Colombo` timezone when determining the daily time range.

**2. Create Calendar Event**

This tool creates a new Google Calendar event using the supplied title, start time and end time.

A confirmation step was included before event creation. The user must approve the proposed event before it is added to the calendar.

#### Integrating the calendar tools into the agent

The calendar functions were imported into `rag_memory_agent.py` and registered alongside the existing calculator, memory and RAG tools.

The final agent therefore provides five registered tools:

- Calculator Tool
- Memory Search Tool
- RAG Search Tool
- Calendar Schedule Tool
- Calendar Event Creation Tool

## 4. Results and Evidence

The following tests were performed to verify the implementation.

### Part A – Calculator and Multiple Tools

| Test | User Query / Activity | Result |
|---|---|---|
| 1 | Calculate 25 × 4 | Calculation completed successfully; result was 100. |
| 2 | What is the date today? | Current date and time retrieved successfully. |
| 3 | Open Notepad and write Hello Students | Notepad opened and text was entered successfully. |
| 4 | Find all PDF files in `D:\MSC AI` | Search executed, but no matching PDF files were found. |
| 5 | Create a file called `test.txt` with Hello World | File creation functionality was tested. |
| 6 | Show my computer specifications | System information functionality was tested. |

### Part B – Memory

The agent was tested by storing the name `Alex` and subsequently asking:

**Question:** What is my name?

**Result:** The agent successfully retrieved the stored information and identified the name as Alex.

### Part C – RAG Integration

The agent was tested using the following question:

**Question:** List the computing degrees mentioned in the handbook.

**Result:** The RAG-powered agent retrieved relevant information from the university handbook and returned the following degree names:

1. Bachelor of Science in Management Information Systems (Special).
2. Bachelor of Science (Honours) in Software Engineering.

The calculator and memory tools were also tested successfully through the integrated agent.

### Part D – Google Calendar Integration

The following tests were performed:

| Test | Activity | Result |
|---|---|---|
| 1 | Connect to Google Calendar using OAuth | Successfully authenticated. |
| 2 | Retrieve today's calendar schedule | Calendar schedule retrieval tested successfully. |
| 3 | Request creation of a test event and reject confirmation | Event creation was cancelled. |
| 4 | Request creation of an event and approve confirmation | Event was successfully created. |

The successful event creation test used the following details:

- **Event:** Lab 06 Final Test
- **Date:** 30 November 2026
- **Start time:** 2:00 PM
- **End time:** 3:00 PM

The event was successfully created and subsequently verified in Google Calendar.

### Screenshots

Screenshots of the implementation and test outputs are organised into separate folders:

- `Part_A/` – Calculator and additional tool tests.
- `Part_B/` – Memory storage and retrieval.
- `Part_C/` – RAG question and answer, including integrated tool tests.
- `Part_D/` – Google Calendar schedule retrieval, event cancellation and successful event creation.

## 5. Observations

- A locally hosted LLM can be extended with external tools to perform practical tasks rather than only generating text.
- Tool integration allows the agent to select appropriate functions based on user queries.
- SQLite provides persistent storage that allows information to be retrieved across interactions.
- Integrating RAG allows the agent to answer questions using information retrieved from an external knowledge base.
- Google OAuth authentication is required to access the user's Google Calendar securely.
- The confirmation step helps prevent calendar events from being created without the user's approval.
- During implementation, some tool calls required additional handling to ensure that the arguments supplied by the LLM matched the expected function parameters.
- Explicit routing was also useful for handling calendar schedule queries reliably.
- Correctly configuring the ChromaDB directory was important to ensure that the RAG agent accessed the existing document collection rather than an empty database.

## 6. Learning Outcomes

Through this practical, I gained experience in:

- Building a tool-using AI agent with Ollama and LangChain.
- Creating and registering Python functions as tools for an LLM.
- Implementing an agent execution loop to handle tool calls.
- Extending an AI agent with operating-system and file-management functionality.
- Implementing persistent memory using SQLite.
- Integrating a previously developed RAG pipeline into an AI agent.
- Connecting external APIs using Google OAuth authentication.
- Retrieving calendar events and creating events programmatically.
- Implementing confirmation-based actions for external services.
- Testing, debugging and integrating multiple tools into a single AI agent.

Overall, this practical demonstrated how an LLM can be developed into a more capable AI agent by combining tool usage, persistent memory, document retrieval and external API integration.

## 7. Files and Project Structure

```text
lab_sheet_06/
│
├── README.md
├── .gitignore
├── requirements.txt
│
├── calculator_agent.py
├── memory_agent.py
├── rag_memory_agent.py
├── calendar_tools.py
│
├── Part_A/
├── Part_B/
├── Part_C/
└── Part_D/
```

**Note:** Google authentication files and locally generated database/cache files are excluded from the GitHub repository for security and organisation purposes.

## 8. Generative AI Declaration

Generative AI tools were used in an assistive role for planning, technical guidance, debugging support and language refinement during this practical. The implementation was executed and tested in the local development environment, and the results were reviewed during the practical work.

The required signed Generative AI Declaration is provided separately as part of the overall coursework submission.