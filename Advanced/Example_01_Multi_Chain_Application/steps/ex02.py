import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain, SimpleSequentialChain, SequentialChain
from langchain.prompts import PromptTemplate

col1, col2 = st.columns([1, 2])

st.title("Example 01 Multi Chain Application")
st.write("Step 2: Kernbausteine geladen.")
