import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate, ChatPromptTemplate
from langchain.chains import LLMChain

# Page configuration
st.set_page_config(page_title="Prompt Templates", page_icon="📋", layout="wide")

st.title("📋 Prompt Templates with LangChain")
st.markdown("### Learn to use reusable prompt templates")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)

# Template examples
st.subheader("🎯 Select a Template Type")
template_type = st.selectbox(
    "Choose template:",
    ["Simple Template", "Multi-Variable Template", "Chat Template", "Few-Shot Template"]
)

# Template demonstrations
if template_type == "Simple Template":
    st.markdown("### Simple Template with One Variable")
    st.code("""template = "Tell me a joke about {topic}"
prompt = PromptTemplate(template=template, input_variables=["topic"])""")
    
    topic = st.text_input("Topic:", placeholder="e.g., programming")
    
    if st.button("Generate") and api_key and topic:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            template = "Tell me a joke about {topic}"
            prompt = PromptTemplate(template=template, input_variables=["topic"])
            chain = LLMChain(llm=llm, prompt=prompt)
            result = chain.run(topic=topic)
            st.success(result)
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif template_type == "Multi-Variable Template":
    st.markdown("### Template with Multiple Variables")
    st.code("""template = "Write a {length} {style} story about {subject}"
prompt = PromptTemplate(template=template, input_variables=["length", "style", "subject"])""")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        length = st.selectbox("Length:", ["short", "medium", "long"])
    with col2:
        style = st.selectbox("Style:", ["funny", "serious", "mysterious"])
    with col3:
        subject = st.text_input("Subject:", placeholder="e.g., robot")
    
    if st.button("Generate") and api_key and subject:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            template = "Write a {length} {style} story about {subject}"
            prompt = PromptTemplate(template=template, input_variables=["length", "style", "subject"])
            chain = LLMChain(llm=llm, prompt=prompt)
            result = chain.run(length=length, style=style, subject=subject)
            st.success(result)
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif template_type == "Chat Template":
    st.markdown("### Chat-Style Template")
    st.code("""from langchain.prompts import ChatPromptTemplate
template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that specializes in {domain}"),
    ("user", "{question}")
])""")
    
    domain = st.text_input("Domain:", placeholder="e.g., cooking")
    question = st.text_input("Question:", placeholder="Your question")
    
    if st.button("Generate") and api_key and domain and question:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            template = ChatPromptTemplate.from_messages([
                ("system", "You are a helpful assistant that specializes in {domain}"),
                ("user", "{question}")
            ])
            chain = LLMChain(llm=llm, prompt=template)
            result = chain.run(domain=domain, question=question)
            st.success(result)
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif template_type == "Few-Shot Template":
    st.markdown("### Few-Shot Learning Template")
    st.code("""template = '''Examples:
Input: Happy
Output: 😊
Input: Sad
Output: 😢

Input: {emotion}
Output:'''""")
    
    emotion = st.text_input("Emotion:", placeholder="e.g., excited")
    
    if st.button("Generate") and api_key and emotion:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            template = """Examples:
Input: Happy
Output: 😊
Input: Sad  
Output: 😢
Input: Angry
Output: 😠

Input: {emotion}
Output:"""
            prompt = PromptTemplate(template=template, input_variables=["emotion"])
            chain = LLMChain(llm=llm, prompt=prompt)
            result = chain.run(emotion=emotion)
            st.success(result)
        except Exception as e:
            st.error(f"Error: {str(e)}")
