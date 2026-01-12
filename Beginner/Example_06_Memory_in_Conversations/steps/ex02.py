import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

st.title("Example 06 Memory in Conversations")
st.write("Step 2: Kernbausteine geladen.")
