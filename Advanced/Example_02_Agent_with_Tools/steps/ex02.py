import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.agents import AgentType, initialize_agent, load_tools
from langchain_community.utilities import SerpAPIWrapper
import os

task = st.text_area(
    "Enter a task that requires tool usage:",
    placeholder="e.g., What is 25% of 840? or Search for information about LangChain",
    height=100
)

st.title("Example 02 Agent with Tools")
st.write("Step 2: Kernbausteine geladen.")
