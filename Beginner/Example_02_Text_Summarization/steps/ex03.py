import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains.summarize import load_summarize_chain
from langchain.docstore.document import Document
from langchain.text_splitter import CharacterTextSplitter

# Page configuration
st.set_page_config(page_title="Text Summarization", page_icon="📝", layout="wide")

st.title("📝 Text Summarization with LangChain")
st.markdown("### Summarize long texts using AI")

# Sidebar for API key and settings
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.3, step=0.1)
    chain_type = st.selectbox("Chain Type", ["map_reduce", "stuff", "refine"])
    st.markdown("---")
    st.markdown("### Chain Types")
    st.markdown("**stuff**: Simplest, puts all text in one prompt")
    st.markdown("**map_reduce**: Summarizes chunks then combines")
    st.markdown("**refine**: Iteratively refines summary")

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Input Text")
    text_input = st.text_area(
        "Enter or paste the text you want to summarize:",
        height=400,
        placeholder="Paste your text here..."
    )
    
    summarize_button = st.button("🚀 Summarize", type="primary", use_container_width=True)

with col2:
    st.subheader("Summary")
    summary_placeholder = st.empty()

# Process summarization
if summarize_button:
    if not api_key:
        st.error("Please provide an OpenAI API key in the sidebar.")
        st.stop()
    
    if not text_input.strip():
        st.error("Please enter some text to summarize.")
        st.stop()
    
    with st.spinner("Generating summary..."):
        try:
            # Initialize the LLM
            llm = ChatOpenAI(
                api_key=api_key,
                temperature=temperature,
                model="gpt-3.5-turbo"
            )
            
            # Split text into chunks if needed
            text_splitter = CharacterTextSplitter(
                separator="\n",
                chunk_size=1000,
                chunk_overlap=200
            )
            
            texts = text_splitter.split_text(text_input)
            docs = [Document(page_content=t) for t in texts]
            
            # Load summarization chain
            chain = load_summarize_chain(llm, chain_type=chain_type)
            
            # Generate summary
            summary = chain.run(docs)
            
            # Display summary
            with col2:
                summary_placeholder.markdown(summary)
                
                # Show statistics
                st.markdown("---")
                st.markdown("### Statistics")
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Original Words", len(text_input.split()))
                with col_b:
                    st.metric("Summary Words", len(summary.split()))
                with col_c:
                    compression = round((1 - len(summary.split()) / len(text_input.split())) * 100, 1)
                    st.metric("Compression", f"{compression}%")
        
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Example text
with st.expander("📚 Load Example Text"):
    if st.button("Load Sample Article"):
        example_text = """
        Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to natural intelligence displayed by animals including humans. 
        AI research has been defined as the field of study of intelligent agents, which refers to any system that perceives its environment and takes 
        actions that maximize its chance of achieving its goals. The term "artificial intelligence" had previously been used to describe machines that 
        mimic and display "human" cognitive skills that are associated with the human mind, such as "learning" and "problem-solving". This definition 
        has since been rejected by major AI researchers who now describe AI in terms of rationality and acting rationally, which does not limit how 
        intelligence can be articulated.
        
        AI applications include advanced web search engines, recommendation systems, understanding human speech, self-driving cars, automated decision-making, 
        and competing at the highest level in strategic game systems. As machines become increasingly capable, tasks considered to require "intelligence" 
        are often removed from the definition of AI, a phenomenon known as the AI effect. For instance, optical character recognition is frequently excluded 
        from things considered to be AI, having become a routine technology.
        
        Artificial intelligence was founded as an academic discipline in 1956, and in the years since it has experienced several waves of optimism, 
        followed by disappointment and the loss of funding, followed by new approaches, success, and renewed funding. AI research has tried and discarded 
        many different approaches, including simulating the brain, modeling human problem solving, formal logic, large databases of knowledge, and imitating 
        animal behavior. In the first decades of the 21st century, highly mathematical and statistical machine learning has dominated the field, and this 
        technique has proved highly successful, helping to solve many challenging problems throughout industry and academia.
        """
        st.session_state.example_loaded = example_text
        st.rerun()

if "example_loaded" in st.session_state:
    text_input = st.session_state.example_loaded
    del st.session_state.example_loaded
