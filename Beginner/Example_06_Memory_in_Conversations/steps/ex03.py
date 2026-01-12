import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

# Page configuration
st.set_page_config(page_title="Memory in Conversations", page_icon="🧠", layout="wide")

st.title("🧠 Memory in Conversations")
st.markdown("### Chatbot with conversation memory")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)
    st.markdown("---")
    st.markdown("### Memory Info")
    st.markdown("ConversationBufferMemory stores the entire conversation history.")
    if st.button("Clear Memory"):
        if "memory" in st.session_state:
            st.session_state.memory.clear()
        if "messages" in st.session_state:
            st.session_state.messages = []
        st.rerun()

# Initialize memory and messages
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(return_messages=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    if not api_key:
        st.error("Please provide an OpenAI API key.")
        st.stop()
    
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            
            conversation = ConversationChain(
                llm=llm,
                memory=st.session_state.memory,
                verbose=False
            )
            
            response = conversation.predict(input=prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Show memory content
with st.expander("🔍 View Memory Buffer"):
    if hasattr(st.session_state.memory, 'buffer'):
        st.text(st.session_state.memory.buffer)
    else:
        st.info("Memory is empty")
