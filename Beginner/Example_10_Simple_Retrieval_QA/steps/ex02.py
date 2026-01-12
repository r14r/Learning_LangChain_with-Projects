import streamlit as st
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.text_splitter import CharacterTextSplitter
from langchain.docstore.document import Document

doc_input = st.text_area(
    "Enter your document text:",
    height=200,
    placeholder="Paste your document content here..."
)

st.title("Example 10 Simple Retrieval QA")
st.write("Step 2: Kernbausteine geladen.")
