import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

tab1, tab2, tab3 = st.tabs(["Simple Chain", "Sequential Operations", "Chain Composition"])

st.title("Example 05 Chain Basics")
st.write("Step 2: Kernbausteine geladen.")
