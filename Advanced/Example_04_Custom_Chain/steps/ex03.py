import streamlit as st
from langchain_openai import ChatOpenAI

# Page configuration
st.set_page_config(page_title="Custom Chain", page_icon="🚀", layout="wide")

st.title("🚀 Custom Chain")
st.markdown("### Custom Chain implementation")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)

# Main content
st.info("This is a Custom Chain example. Configure the sidebar and add your content here.")

# Placeholder for implementation
st.markdown("### Implementation")
st.markdown("Add your Custom_Chain implementation here.")

if st.button("Run Example"):
    if not api_key:
        st.error("Please provide an OpenAI API key")
    else:
        st.success("Example ready to run!")
