import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.chains import LLMChain

template_type = st.selectbox(
    "Choose template:",
    ["Simple Template", "Multi-Variable Template", "Chat Template", "Few-Shot Template"]
)

st.title("Example 04 Prompt Templates")
st.write("Step 2: Kernbausteine geladen.")
