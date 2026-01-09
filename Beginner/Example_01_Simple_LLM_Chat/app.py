import streamlit as st
import os
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage

# Page configuration
st.set_page_config(page_title="Simple LLM Chat", page_icon="💬", layout="wide")

st.title("💬 Simple LLM Chat")
st.markdown("### A basic chatbot using LangChain and OpenAI")

# Sidebar for API key
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This is a simple chatbot that uses LangChain to interact with OpenAI's language models.")

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("What would you like to know?"):
    # Check if API key is provided
    if not api_key:
        st.error("Please provide an OpenAI API key in the sidebar.")
        st.stop()
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        try:
            # Initialize the LLM
            llm = ChatOpenAI(
                api_key=api_key,
                temperature=temperature,
                model="gpt-3.5-turbo"
            )
            
            # Create message list
            messages = [
                SystemMessage(content="You are a helpful assistant."),
            ]
            
            # Add chat history
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    messages.append(AIMessage(content=msg["content"]))
            
            # Get response
            response = llm.invoke(messages)
            full_response = response.content
            
            # Display response
            message_placeholder.markdown(full_response)
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Clear chat button
if st.sidebar.button("Clear Chat History"):
    st.session_state.messages = []
    st.rerun()
