import streamlit as st
from langchain.text_splitter import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
    TokenTextSplitter
)
from langchain.docstore.document import Document

# Page configuration
st.set_page_config(page_title="Text Splitter", page_icon="✂️", layout="wide")

st.title("✂️ Text Splitter")
st.markdown("### Split long texts into manageable chunks")

# Sidebar
with st.sidebar:
    st.header("Splitter Configuration")
    splitter_type = st.selectbox(
        "Splitter Type:",
        ["Character", "Recursive Character", "Token"]
    )
    
    chunk_size = st.slider("Chunk Size", 100, 2000, 500, 100)
    chunk_overlap = st.slider("Chunk Overlap", 0, 500, 50, 10)
    
    st.markdown("---")
    st.markdown("""
    **Chunk Size**: Maximum size of each chunk
    **Overlap**: Characters shared between chunks
    """)

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Input Text")
    text_input = st.text_area(
        "Enter or paste text to split:",
        height=400,
        placeholder="Paste your long text here..."
    )
    
    if st.button("✂️ Split Text", type="primary"):
        if not text_input.strip():
            st.error("Please enter some text to split")
            st.stop()
        
        st.session_state.split_text = text_input
        st.session_state.do_split = True

with col2:
    st.subheader("📦 Chunks")
    
    if hasattr(st.session_state, 'do_split') and st.session_state.do_split:
        try:
            # Select splitter
            if splitter_type == "Character":
                splitter = CharacterTextSplitter(
                    separator="\n\n",
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap,
                    length_function=len
                )
            elif splitter_type == "Recursive Character":
                splitter = RecursiveCharacterTextSplitter(
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap,
                    length_function=len,
                    separators=["\n\n", "\n", " ", ""]
                )
            else:  # Token
                try:
                    splitter = TokenTextSplitter(
                        chunk_size=chunk_size,
                        chunk_overlap=chunk_overlap
                    )
                except:
                    st.error("TokenTextSplitter requires tiktoken. Using CharacterTextSplitter instead.")
                    splitter = CharacterTextSplitter(
                        chunk_size=chunk_size,
                        chunk_overlap=chunk_overlap
                    )
            
            # Split text
            chunks = splitter.split_text(st.session_state.split_text)
            
            # Display statistics
            st.success(f"✅ Created {len(chunks)} chunks")
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.metric("Total Chunks", len(chunks))
            with col_b:
                avg_size = sum(len(c) for c in chunks) / len(chunks) if chunks else 0
                st.metric("Avg Chunk Size", f"{int(avg_size)} chars")
            with col_c:
                st.metric("Original Size", f"{len(st.session_state.split_text)} chars")
            
            # Display chunks
            st.markdown("---")
            for i, chunk in enumerate(chunks):
                with st.expander(f"Chunk {i+1} ({len(chunk)} characters)"):
                    st.text_area("", chunk, height=150, key=f"chunk_{i}", disabled=True)
            
            st.session_state.do_split = False
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Example text
with st.expander("📚 Load Example Text"):
    if st.button("Load Sample Document"):
        example = """Machine learning is a subset of artificial intelligence that focuses on the development of algorithms and statistical models that enable computer systems to improve their performance on a specific task through experience.

The field of machine learning has its roots in statistics, computer science, and cognitive science. It emerged as a distinct field in the 1950s and has since become one of the most important and rapidly growing areas of computer science.

There are three main types of machine learning: supervised learning, unsupervised learning, and reinforcement learning. Supervised learning involves training a model on labeled data, where the correct output is known. Unsupervised learning deals with finding patterns in unlabeled data. Reinforcement learning involves training agents to make sequences of decisions by rewarding desired behaviors.

Deep learning, a subset of machine learning, uses neural networks with multiple layers to progressively extract higher-level features from raw input. This approach has led to significant breakthroughs in areas such as computer vision, natural language processing, and speech recognition.

The applications of machine learning are vast and continue to expand. They include recommendation systems, fraud detection, medical diagnosis, autonomous vehicles, and many more. As computing power increases and more data becomes available, the potential for machine learning to transform various industries grows exponentially."""
        
        st.session_state.example_loaded = example
        st.rerun()

if hasattr(st.session_state, 'example_loaded'):
    text_input = st.session_state.example_loaded
    del st.session_state.example_loaded
