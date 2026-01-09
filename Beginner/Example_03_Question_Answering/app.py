import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# Page configuration
st.set_page_config(page_title="Question Answering", page_icon="❓", layout="wide")

st.title("❓ Question Answering System")
st.markdown("### Ask questions about provided context")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.0, step=0.1)
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This app answers questions based on the context you provide.")

# Main content
st.subheader("📄 Context")
context = st.text_area(
    "Provide context or information:",
    height=200,
    placeholder="Enter the context here..."
)

st.subheader("❓ Question")
question = st.text_input(
    "Ask a question about the context:",
    placeholder="What would you like to know?"
)

# Answer button
if st.button("🔍 Get Answer", type="primary"):
    if not api_key:
        st.error("Please provide an OpenAI API key in the sidebar.")
        st.stop()
    
    if not context.strip():
        st.error("Please provide context.")
        st.stop()
    
    if not question.strip():
        st.error("Please enter a question.")
        st.stop()
    
    with st.spinner("Generating answer..."):
        try:
            # Initialize LLM
            llm = ChatOpenAI(
                api_key=api_key,
                temperature=temperature,
                model="gpt-3.5-turbo"
            )
            
            # Create prompt template
            template = """Based on the following context, answer the question. If the answer cannot be found in the context, say "I cannot answer this question based on the given context."

Context: {context}

Question: {question}

Answer:"""
            
            prompt = PromptTemplate(
                template=template,
                input_variables=["context", "question"]
            )
            
            # Create chain
            chain = LLMChain(llm=llm, prompt=prompt)
            
            # Get answer
            answer = chain.run(context=context, question=question)
            
            # Display answer
            st.subheader("💡 Answer")
            st.success(answer)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Example
with st.expander("📚 Load Example"):
    if st.button("Load Sample Context & Question"):
        st.session_state.example_context = """
        Python is a high-level, interpreted programming language created by Guido van Rossum 
        and first released in 1991. Python emphasizes code readability with its notable use 
        of significant whitespace. It supports multiple programming paradigms, including 
        procedural, object-oriented, and functional programming. Python is dynamically typed 
        and garbage-collected. It has a comprehensive standard library, which is one of its 
        greatest strengths. Python is widely used in web development, data analysis, 
        artificial intelligence, scientific computing, and automation.
        """
        st.session_state.example_question = "Who created Python and when was it first released?"
        st.rerun()

# Load example if requested
if "example_context" in st.session_state:
    context = st.session_state.example_context
    question = st.session_state.example_question
    del st.session_state.example_context
    del st.session_state.example_question
