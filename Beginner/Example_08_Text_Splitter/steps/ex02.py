import streamlit as st
from langchain.text_splitter import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
    TokenTextSplitter
)
from langchain.docstore.document import Document

col1, col2 = st.columns([1, 1])

st.title("Example 08 Text Splitter")
st.write("Step 2: Kernbausteine geladen.")
