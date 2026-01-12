import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains.summarize import load_summarize_chain
from langchain.docstore.document import Document
from langchain.text_splitter import CharacterTextSplitter

col1, col2 = st.columns([1, 1])

st.title("Example 02 Text Summarization")
st.write("Step 2: Kernbausteine geladen.")
