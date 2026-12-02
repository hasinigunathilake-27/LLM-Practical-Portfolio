
import os
import tempfile
import streamlit as st

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma


# Model configuration
LLM_MODEL = "llama3.2:3b"
EMBEDDING_MODEL = "qwen3-embedding:0.6b"


# Streamlit page configuration
st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓"
)

st.title("🎓 University AI Assistant")
st.write("Upload university PDFs and ask questions about their content.")


# Initialize session state
if "vector_database" not in st.session_state:
    st.session_state.vector_database = None

if "uploaded_names" not in st.session_state:
    st.session_state.uploaded_names = []


# Initialize models
@st.cache_resource
def load_models():

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    llm = ChatOllama(
        model=LLM_MODEL,
        temperature=0
    )

    return embeddings, llm


embeddings, llm = load_models()


# PDF upload section
st.subheader("📄 Upload your PDF documents")

uploaded_files = st.file_uploader(
    "Choose one or more PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# Process uploaded PDFs
if st.button("Process PDF Documents"):

    if not uploaded_files:
        st.warning("Please upload at least one PDF.")
    else:

        all_documents = []

        with st.spinner("Reading your PDF documents..."):

            with tempfile.TemporaryDirectory() as temp_folder:

                for uploaded_file in uploaded_files:

                    file_path = os.path.join(
                        temp_folder,
                        uploaded_file.name
                    )

                    with open(file_path, "wb") as file:
                        file.write(uploaded_file.getvalue())

                    loader = PyMuPDFLoader(file_path)

                    documents = loader.load()

                    for document in documents:
                        document.metadata["source"] = uploaded_file.name

                    all_documents.extend(documents)

        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = text_splitter.split_documents(all_documents)

        if not chunks:
            st.error("No readable text was found in the uploaded PDFs.")
        else:

            with st.spinner("Creating embeddings and building the database..."):

                # Create a fresh database for these uploaded documents
                vector_database = Chroma.from_documents(
                    documents=chunks,
                    embedding=embeddings
                )

                st.session_state.vector_database = vector_database

                st.session_state.uploaded_names = [
                    file.name for file in uploaded_files
                ]

            st.success(
                f"Successfully processed {len(uploaded_files)} PDF(s) "
                f"and created {len(chunks)} text chunks!"
            )


# Display uploaded documents
if st.session_state.uploaded_names:

    st.subheader("Processed documents")

    for name in st.session_state.uploaded_names:
        st.write("📄", name)


# Question and answer section
st.divider()

st.subheader("💬 Ask a question")

question = st.text_input(
    "Enter your question about the uploaded documents:"
)


if st.button("Get Answer"):

    if st.session_state.vector_database is None:

        st.warning("Please upload and process PDF documents first.")

    elif not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching documents and generating an answer..."):

            retrieved_docs = (
                st.session_state.vector_database.similarity_search(
                    question,
                    k=4
                )
            )

            context = "\n\n".join(
                doc.page_content for doc in retrieved_docs
            )

            prompt = f"""
You are a helpful university document assistant.

Answer the question using only the information in the
provided document context.

If the answer is not available in the context,
clearly state that the documents do not provide the answer.

Context:
{context}

Question:
{question}

Answer:
"""

            response = llm.invoke(prompt)

        st.subheader("Answer")
        st.write(response.content)

        # Display retrieved document sources
        st.subheader("📚 Retrieved sources")

        for document in retrieved_docs:

            source = document.metadata.get(
                "source", "Unknown document"
            )

            page = document.metadata.get(
                "page", "Unknown"
            )

            st.write(
                f"Document: {source} | Page: {page + 1 if isinstance(page, int) else page}"
            )
