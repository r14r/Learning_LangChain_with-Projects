import streamlit as st
from langchain_openai import ChatOpenAI

# Page configuration
st.set_page_config(page_title="Document QA with Sources", page_icon="🚀", layout="wide")

st.title("🚀 Document QA with Sources")
st.markdown("### Document QA with Sources implementation")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)

# Main content
st.info("This is a Document QA with Sources example. Configure the sidebar and add your content here.")

# Placeholder for implementation
st.markdown("### Implementation")
st.markdown("Add your Document_QA_with_Sources implementation here.")

if st.button("Run Example"):
    if not api_key:
        st.error("Please provide an OpenAI API key")
    else:
        st.success("Example ready to run!")
