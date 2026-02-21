import os
import time
import streamlit as st

from dotenv import load_dotenv
load_dotenv()

# ===== LangChain imports =====
from langchain_groq import ChatGroq
from langchain_openai import OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFDirectoryLoader


# ===== API KEYS =====
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

groq_api_key = os.getenv("GROQ_API_KEY")


# ===== LLM =====
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama-3.1-8b-instant"
)


# ===== PROMPT (FIXED) =====
prompt = ChatPromptTemplate.from_template(
    """
Answer the question ONLY from the provided context.
If answer is not in context, say you don't know.

<context>
{context}
</context>

Question: {input}
"""
)


# ===== VECTOR CREATION =====
def create_vector_embeddings():
    if "vectors" not in st.session_state:

        st.session_state.embeddings = OpenAIEmbeddings()

        # IMPORTANT → folder must exist in project root
        st.session_state.loader = PyPDFDirectoryLoader("research-paper")

        st.session_state.docs = st.session_state.loader.load()

        st.session_state.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        st.session_state.final_documents = st.session_state.text_splitter.split_documents(
            st.session_state.docs[:50]
        )

        st.session_state.vectors = FAISS.from_documents(
            st.session_state.final_documents,
            st.session_state.embeddings
        )


# ===== UI =====
st.title("📄 RAG Q&A with Research Papers")

user_prompt = st.text_input("Enter your query from the research paper")


# ===== EMBEDD BUTTON =====
if st.button("Document Embedding"):
    create_vector_embeddings()
    st.success("Vector Database is ready ✅")


# ===== QUERY =====
if user_prompt:

    if "vectors" not in st.session_state:
        st.warning("Please create embeddings first")
        st.stop()

    document_chain = create_stuff_documents_chain(llm, prompt)
    retriever = st.session_state.vectors.as_retriever()

    retrieval_chain = create_retrieval_chain(retriever, document_chain)

    start = time.process_time()

    response = retrieval_chain.invoke({"input": user_prompt})

    end = time.process_time()

    st.write(response["answer"])
    st.caption(f"Response time: {end-start:.2f}s")

    # ===== DEBUG VIEW =====
    with st.expander("Document Similarity Search"):
        for i, doc in enumerate(response["context"]):
            st.write(doc.page_content)
            st.write("--------------------")