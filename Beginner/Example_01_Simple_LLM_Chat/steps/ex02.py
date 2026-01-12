import streamlit as st
import os
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage

st.title("Example 01 Simple LLM Chat")
st.write("Step 2: Kernbausteine geladen.")
