import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.agents import AgentType, initialize_agent, load_tools
from langchain_community.utilities import SerpAPIWrapper
import os

# Page configuration
st.set_page_config(page_title="Agent with Tools", page_icon="🤖", layout="wide")

st.title("🤖 Agent with Tools")
st.markdown("### Agents that can use tools to accomplish tasks")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    serpapi_key = st.text_input("SerpAPI Key (optional):", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.0, 0.1)
    
    st.markdown("---")
    st.markdown("""
    **Available Tools:**
    - llm-math: Mathematical calculations
    - wikipedia: Wikipedia search
    - serpapi (if key provided): Google search
    """)

# Main content
st.subheader("🎯 Task for Agent")
task = st.text_area(
    "Enter a task that requires tool usage:",
    placeholder="e.g., What is 25% of 840? or Search for information about LangChain",
    height=100
)

if st.button("🚀 Run Agent", type="primary"):
    if not api_key:
        st.error("Please provide an OpenAI API key")
        st.stop()
    
    if not task:
        st.error("Please enter a task")
        st.stop()
    
    with st.spinner("Agent is working..."):
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            
            # Load tools
            tool_names = ["llm-math", "wikipedia"]
            
            if serpapi_key:
                os.environ["SERPAPI_API_KEY"] = serpapi_key
                tool_names.append("serpapi")
            
            tools = load_tools(tool_names, llm=llm)
            
            # Initialize agent
            agent = initialize_agent(
                tools,
                llm,
                agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                verbose=True,
                handle_parsing_errors=True
            )
            
            # Run agent
            response = agent.run(task)
            
            # Display result
            st.success("✅ Agent completed the task!")
            st.markdown("### 🎯 Result")
            st.info(response)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
            if "serpapi" in str(e).lower():
                st.info("Note: SerpAPI requires an API key from https://serpapi.com/")

# Examples
with st.expander("📚 Example Tasks"):
    st.markdown("""
    **Math Examples:**
    - What is the square root of 144?
    - Calculate 15% of 3500
    
    **Wikipedia Examples:**
    - Tell me about artificial intelligence
    - What is machine learning?
    
    **Search Examples (requires SerpAPI):**
    - What's the latest news about AI?
    - Find information about LangChain framework
    """)

# Info
with st.expander("ℹ️ About Agents"):
    st.markdown("""
    **Agents** are LLMs that can use tools to accomplish tasks:
    
    **How they work:**
    1. Receive a task
    2. Decide which tool to use
    3. Use the tool
    4. Observe the result
    5. Decide next action or provide final answer
    
    **Agent Types:**
    - **Zero-shot ReAct**: Reasons and acts based on tool descriptions
    - **Conversational**: Optimized for conversations
    - **Self-ask with search**: Breaks down questions
    """)
