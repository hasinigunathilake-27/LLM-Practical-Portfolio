# Lab Sheet 05 – Retrieval-Augmented Generation (RAG) Pipeline

## 1. Laboratory Session

**Module:** PUSL 3205 – Large Language Models and Generative AI

**Laboratory:** Lab Sheet 05

**Title:** Retrieval-Augmented Generation (RAG) Pipeline

## 2. Objective

The objective of this practical was to understand and implement a basic Retrieval-Augmented Generation (RAG) system using Large Language Models (LLMs).

The practical involved setting up a Python environment, installing and configuring an LLM and an embedding model, loading university PDF documents, splitting the documents into smaller text chunks, generating embeddings, and storing them in ChromaDB.

A question-answering pipeline was then developed to retrieve relevant information from the stored documents and generate answers using an LLM.

## 3. Tools and Technologies

The following tools and technologies were used:

- **Python 3.12:** Main programming language.
- **Visual Studio Code:** Development environment.
- **Ollama:** Used to run language and embedding models locally.
- **Llama 3.2 3B:** Language model used for answer generation.
- **Qwen3 Embedding 0.6B:** Embedding model used to convert text into vector representations.
- **LangChain:** Framework used to connect document loaders, text splitters, embeddings, vector databases and language models.
- **ChromaDB:** Vector database used to store and retrieve document embeddings.
- **PyMuPDF:** Used for loading PDF documents.
- **Streamlit:** Used to develop a web-based interface.

## 4. Environment Setup

A Python virtual environment named `rag_env` was created to manage the project dependencies.

The required libraries were installed using pip.

```bash
py -3.12 -m venv rag_env

.\rag_env\Scripts\Activate.ps1

python -m pip install --upgrade pip

pip install langchain langchain-community langchain-ollama langchain-chroma chromadb streamlit pymupdf python-docx sentence-transformers python-dotenv
```

The installed dependencies were saved using:

```bash
pip freeze > requirements.txt
```

The Ollama models used in the practical were:

```bash
ollama pull llama3.2:3b

ollama pull qwen3-embedding:0.6b
```

Both models were tested locally to verify that they were available.

## 5. Tasks and Implementation

### 5.1 Loading PDF Documents

A university computing award handbook PDF was placed inside the `documents` folder.

The `ingest.py` file was developed to load PDF documents using `PyMuPDFLoader`.

The program searches the documents folder for PDF files and loads their contents for further processing.

### 5.2 Splitting Documents into Chunks

The loaded document contents were divided into smaller text chunks using `RecursiveCharacterTextSplitter`.

The following configuration was used:

- Chunk size: 1000 characters
- Chunk overlap: 200 characters

Chunking allows the system to process and retrieve smaller, relevant sections instead of searching through an entire document at once.

### 5.3 Generating Embeddings

The Qwen3 Embedding 0.6B model was configured using LangChain's `OllamaEmbeddings`.

The document chunks were converted into vector embeddings, which represent the semantic information contained in the text.

### 5.4 Storing Embeddings in ChromaDB

ChromaDB was used as the vector database.

The generated embeddings and their corresponding document chunks were stored in a persistent database named `chroma_db`.

This allows the system to retrieve relevant document information when a user submits a question.

### 5.5 Developing the RAG Pipeline

The `rag_pipeline.py` file was developed to implement the question-answering process.

The pipeline consists of the following stages:

1. Receive a question from the user.
2. Search ChromaDB for relevant document chunks.
3. Retrieve the four most relevant chunks using similarity search (`k=4`).
4. Combine the retrieved content into a context.
5. Construct a prompt containing the retrieved context and the user's question.
6. Pass the prompt to Llama 3.2 3B.
7. Display the generated answer.

The system was also instructed to indicate when the answer was not available in the retrieved document context.

### 5.6 Developing the Streamlit Application

An `app.py` file was prepared to provide a web-based interface for interacting with the RAG system.

The application was designed to allow users to upload PDF documents, process their contents and ask questions based on the uploaded material.

The implementation was prepared as part of the PDF-upload extension of the practical.

## 6. Results and Outputs

### 6.1 Document Ingestion Results

The university handbook was successfully loaded and processed.

The following output was obtained:

```text
Starting document ingestion...

Loading: COMPUTING AWARD HANDBOOK_MOHE (2).pdf

Total pages loaded: 20
Total text chunks created: 40

Vector database created successfully!

Document ingestion completed successfully!
```

**Observation:** The 20-page PDF was successfully divided into 40 text chunks and stored in ChromaDB.

### 6.2 RAG Question-Answering Results

The RAG pipeline was executed successfully using:

```bash
python rag_pipeline.py
```

The system accepted questions through the terminal, retrieved relevant document content and generated answers using Llama 3.2 3B.

Example questions tested included:

- What are the main subjects in the Computer Science degree program?
- What is the purpose of the degree program?

The system generated responses based on the retrieved document context.

The responses also demonstrated that answer quality depends on the relevance and quality of the retrieved chunks.

A more specific question about the Bachelor of Science in Management Information Systems programme produced a relevant response. The generated answer described the programme's focus on providing education in management information systems and supporting organisational operations. This test demonstrated that question specificity can influence retrieval relevance and the quality of generated answers.

### 6.3 Generated Files

The following files and folders were created during the practical:

| File or folder | Purpose |
|---|---|
| `ingest.py` | Loads, splits and processes PDF documents |
| `rag_pipeline.py` | Implements document retrieval and answer generation |
| `app.py` | Streamlit interface for PDF upload and question answering |
| `requirements.txt` | Records the Python dependencies |
| `documents/` | Stores the source PDF documents |
| `chroma_db/` | Stores the persistent vector database |

## 7. Observations and Challenges

During the practical, several important observations were made:

- Document chunking makes it possible to retrieve smaller and more relevant sections from lengthy PDF documents.
- Embeddings allow the system to identify semantically related content rather than relying only on exact keyword matches.
- ChromaDB provides persistent storage for document embeddings and supports similarity-based retrieval.
- The language model uses the retrieved context to generate answers.
- The quality of the generated answer depends on the relevance of the retrieved document chunks.
- Some generated answers may not directly address the exact wording of a question, even when related information is available in the retrieved context.

One important challenge was understanding how the different components, including the embedding model, vector database, retriever and LLM, work together within a RAG architecture.

## 8. Learning Outcomes

Through this practical, I gained experience in:

- Understanding the fundamental concepts of Retrieval-Augmented Generation.
- Setting up a local LLM development environment using Ollama.
- Working with language and embedding models.
- Loading and processing PDF documents using Python.
- Applying text chunking techniques.
- Generating and storing vector embeddings.
- Using ChromaDB for similarity-based document retrieval.
- Connecting retrieved document content to an LLM for answer generation.
- Developing a basic document-based question-answering application.

This practical provided a foundation for understanding how external knowledge sources can be integrated with LLMs to create document-grounded question-answering systems.

## 9. Generative AI Usage

Generative AI tools were used in an assistive capacity during this practical for technical explanations, planning, troubleshooting and debugging support.

AI-generated suggestions were reviewed and tested during the development process. The implementation, testing and interpretation of the results were undertaken as part of my practical work.

A separate Generative AI Declaration will be included with the overall portfolio submission, following the coursework requirements.

## 10. Screenshots and Evidence

### PDF Ingestion
The PDF document was successfully loaded and divided into 40 text chunks.

![PDF Ingestion Evidence](../screenshots/pdf-ingestion-evidence.png)

### RAG Question Answering
The RAG pipeline successfully retrieved relevant information and generated an answer to a question about the Management Information Systems programme.

![RAG Question Answering](../screenshots/basic-rag-question-answering.png)

### Multiple PDF Upload and Question Answering

An additional Streamlit application was implemented to allow users to upload PDF documents and ask questions about their content.

The application supports:
- Uploading PDF documents through the Streamlit interface.
- Loading and processing the uploaded documents.
- Splitting document content into smaller text chunks.
- Creating embeddings and a vector store for retrieval.
- Generating answers based on the uploaded document content.

The application was tested successfully by uploading a PDF, processing it, and asking a question about its content.

### Additional Evidence

![Multiple PDF Upload](../screenshots/multi-pdf-upload.png)

![Single PDF Upload](../screenshots/single-pdf-upload.png)


![PDF Question Answering](../screenshots/pdf-question-answering (part 1).png)

![PDF Question Answering](../screenshots/pdf-question-answering (part 2).png)


