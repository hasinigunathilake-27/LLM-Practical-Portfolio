from pathlib import Path
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama


# Model configuration
LLM_MODEL = "llama3.2:3b"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"

# ChromaDB location
CHROMA_PATH = str(Path(__file__).resolve().parent.parent / "chroma_db")

def create_rag_components():

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    vector_database = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    llm = ChatOllama(
        model=LLM_MODEL,
        temperature=0
    )

    return vector_database, llm


def ask_question(question, vector_database, llm):

    # Retrieve relevant document chunks
    retrieved_docs = vector_database.similarity_search(
        question,
        k=4
    )

    # Combine retrieved text
    context = "\n\n".join(
        doc.page_content for doc in retrieved_docs
    )

    # Create the prompt
    prompt = f"""
You are a helpful university document assistant.

Answer the question using the following context.
If the answer is not available in the context,
clearly say that the document does not provide the answer.

Context:
{context}

Question:
{question}

Answer:
"""

    # Generate the answer
    response = llm.invoke(prompt)

    return response.content


def main():

    print("Initializing RAG system...")

    vector_database, llm = create_rag_components()

    print("\nRAG system is ready!")
    print("Ask questions about your university PDF.")
    print("Type 'exit' to stop.\n")

    while True:

        question = input("Ask a university question: ")

        if question.lower().strip() in ["exit", "quit"]:
            print("Exiting RAG system...")
            break

        if not question.strip():
            continue

        answer = ask_question(
            question,
            vector_database,
            llm
        )

        print("\nAnswer:", answer)
        print("\n" + "-" * 60)


if __name__ == "__main__":
    main()
