import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

# Page configuration
st.set_page_config(page_title="Chain Basics", page_icon="⛓️", layout="wide")

st.title("⛓️ Chain Basics with LangChain")
st.markdown("### Understanding how to chain operations together")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)

# Tabs for different chain examples
tab1, tab2, tab3 = st.tabs(["Simple Chain", "Sequential Operations", "Chain Composition"])

with tab1:
    st.subheader("Simple LLM Chain")
    st.markdown("A basic chain that uses a prompt template with an LLM")
    
    topic = st.text_input("Enter a topic:", key="simple_topic")
    
    if st.button("Run Simple Chain", key="simple_btn") and api_key and topic:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            
            prompt = PromptTemplate(
                input_variables=["topic"],
                template="Write three interesting facts about {topic}"
            )
            
            chain = LLMChain(llm=llm, prompt=prompt)
            result = chain.run(topic)
            
            st.success("✅ Chain Output:")
            st.write(result)
        except Exception as e:
            st.error(f"Error: {str(e)}")

with tab2:
    st.subheader("Sequential Operations")
    st.markdown("Chain multiple operations in sequence")
    
    initial_text = st.text_input("Enter text:", key="seq_text")
    
    if st.button("Run Sequential Chain", key="seq_btn") and api_key and initial_text:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            
            # Step 1: Translate to French
            st.write("**Step 1:** Translating to French...")
            prompt1 = PromptTemplate(
                input_variables=["text"],
                template="Translate this to French: {text}"
            )
            chain1 = LLMChain(llm=llm, prompt=prompt1)
            french_text = chain1.run(initial_text)
            st.info(french_text)
            
            # Step 2: Make it formal
            st.write("**Step 2:** Making it more formal...")
            prompt2 = PromptTemplate(
                input_variables=["text"],
                template="Rewrite this in a more formal style: {text}"
            )
            chain2 = LLMChain(llm=llm, prompt=prompt2)
            formal_text = chain2.run(french_text)
            st.success(formal_text)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

with tab3:
    st.subheader("Chain Composition")
    st.markdown("Compose multiple chains together")
    
    product = st.text_input("Product name:", key="product")
    
    if st.button("Generate Marketing Content", key="comp_btn") and api_key and product:
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            
            # Chain 1: Generate tagline
            tagline_prompt = PromptTemplate(
                input_variables=["product"],
                template="Create a catchy tagline for {product}"
            )
            tagline_chain = LLMChain(llm=llm, prompt=tagline_prompt)
            tagline = tagline_chain.run(product)
            
            # Chain 2: Generate description
            desc_prompt = PromptTemplate(
                input_variables=["product", "tagline"],
                template="Write a product description for {product} with tagline: {tagline}"
            )
            desc_chain = LLMChain(llm=llm, prompt=desc_prompt)
            description = desc_chain.run(product=product, tagline=tagline)
            
            # Display results
            st.success("**Tagline:**")
            st.write(tagline)
            st.success("**Description:**")
            st.write(description)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Info section
with st.expander("ℹ️ About Chains"):
    st.markdown("""
    **What are Chains?**
    - Chains combine multiple components (prompts, LLMs, tools)
    - Enable complex workflows and multi-step reasoning
    - Can be composed and reused
    
    **Types of Chains:**
    - **LLMChain**: Basic chain with prompt + LLM
    - **Sequential Chain**: Chains that run in sequence
    - **Router Chain**: Conditional routing based on input
    """)
