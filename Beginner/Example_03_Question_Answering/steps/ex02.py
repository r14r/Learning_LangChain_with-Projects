import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

context = st.text_area(
    "Provide context or information:",
    height=200,
    placeholder="Enter the context here..."
)
question = st.text_input(
    "Ask a question about the context:",
    placeholder="What would you like to know?"
)

st.title("Example 03 Question Answering")
st.write("Step 2: Kernbausteine geladen.")
