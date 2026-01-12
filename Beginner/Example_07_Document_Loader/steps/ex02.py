import streamlit as st
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain_community.document_loaders import WebBaseLoader
import tempfile
import os

tab1, tab2, tab3 = st.tabs(["📄 Text File", "📕 PDF File", "🌐 Web Page"])

st.title("Example 07 Document Loader")
st.write("Step 2: Kernbausteine geladen.")
