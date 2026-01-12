import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain, SimpleSequentialChain, SequentialChain
from langchain.prompts import PromptTemplate

# Page configuration
st.set_page_config(page_title="Multi-Chain Application", page_icon="⛓️", layout="wide")

st.title("⛓️ Multi-Chain Application")
st.markdown("### Combine multiple chains for complex workflows")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1)

# Main content
st.subheader("🎬 Movie Script Generator")
st.markdown("Generate a complete movie concept with title, synopsis, and review")

col1, col2 = st.columns([1, 2])

with col1:
    genre = st.selectbox("Genre:", ["Sci-Fi", "Comedy", "Drama", "Horror", "Action"])
    theme = st.text_input("Theme:", placeholder="e.g., AI revolution")
    
    generate_btn = st.button("🎬 Generate Script Concept", type="primary")

with col2:
    result_placeholder = st.empty()

if generate_btn:
    if not api_key:
        st.error("Please provide an OpenAI API key")
        st.stop()
    
    if not theme:
        st.error("Please enter a theme")
        st.stop()
    
    with st.spinner("Generating movie concept..."):
        try:
            llm = ChatOpenAI(api_key=api_key, temperature=temperature, model="gpt-3.5-turbo")
            
            # Chain 1: Generate title
            title_template = """Generate a creative movie title for a {genre} film about {theme}.
Just return the title, nothing else.

Title:"""
            title_prompt = PromptTemplate(
                input_variables=["genre", "theme"],
                template=title_template
            )
            title_chain = LLMChain(llm=llm, prompt=title_prompt, output_key="title")
            
            # Chain 2: Generate synopsis
            synopsis_template = """Write a brief synopsis (2-3 sentences) for a {genre} movie titled "{title}" about {theme}.

Synopsis:"""
            synopsis_prompt = PromptTemplate(
                input_variables=["genre", "title", "theme"],
                template=synopsis_template
            )
            synopsis_chain = LLMChain(llm=llm, prompt=synopsis_prompt, output_key="synopsis")
            
            # Chain 3: Generate review
            review_template = """Write a professional movie review (3-4 sentences) for "{title}".
Synopsis: {synopsis}

Review:"""
            review_prompt = PromptTemplate(
                input_variables=["title", "synopsis"],
                template=review_template
            )
            review_chain = LLMChain(llm=llm, prompt=review_prompt, output_key="review")
            
            # Combine chains
            overall_chain = SequentialChain(
                chains=[title_chain, synopsis_chain, review_chain],
                input_variables=["genre", "theme"],
                output_variables=["title", "synopsis", "review"],
                verbose=False
            )
            
            # Execute
            result = overall_chain({"genre": genre, "theme": theme})
            
            # Display results
            with col2:
                st.markdown("### 🎬 Movie Title")
                st.success(result["title"])
                
                st.markdown("### 📝 Synopsis")
                st.info(result["synopsis"])
                
                st.markdown("### ⭐ Review")
                st.write(result["review"])
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Information
with st.expander("ℹ️ About Multi-Chain Applications"):
    st.markdown("""
    **Multi-Chain Applications** combine multiple chains to create complex workflows:
    
    **SimpleSequentialChain**: Output of each chain becomes input of next
    - Single input/output per chain
    - Linear flow
    
    **SequentialChain**: More flexible with multiple inputs/outputs
    - Named variables
    - Complex dependencies
    
    **Benefits:**
    - Break complex tasks into steps
    - Reuse chains
    - Better error handling
    - Easier debugging
    """)
