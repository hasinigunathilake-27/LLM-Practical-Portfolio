
import os
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# Folder containing PDF documents
DOCUMENTS_FOLDER = "documents"

# ChromaDB storage location
CHROMA_PATH = "chroma_db"

# Ollama embedding model
EMBEDDING_MODEL = "qwen3-embedding:0.6b"


def load_pdf_documents():
    """Load all PDF documents from the documents folder."""

    documents = []

    pdf_files = list(Path(DOCUMENTS_FOLDER).glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in the '{DOCUMENTS_FOLDER}' folder."
        )

    for pdf_file in pdf_files:
        print(f"Loading: {pdf_file.name}")

        loader = PyMuPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    print(f"\nTotal pages loaded: {len(documents)}")

    return documents


def split_documents(documents):
    """Split documents into smaller text chunks."""

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Total text chunks created: {len(chunks)}")

    return chunks


def create_vector_database(chunks):
    """Convert text chunks into embeddings and store them."""

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    vector_database = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH
    )

    print("\nVector database created successfully!")

    return vector_database


def main():
    print("Starting document ingestion...\n")

    documents = load_pdf_documents()

    chunks = split_documents(documents)

    create_vector_database(chunks)

    print("\nDocument ingestion completed successfully!")


if __name__ == "__main__":
    main()
def get_vectorstore():

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    vectorstore = Chroma(
        persist_directory=str(
            Path(__file__).resolve().parent.parent / CHROMA_PATH
        ),
        embedding_function=embeddings
    )

    return vectorstore