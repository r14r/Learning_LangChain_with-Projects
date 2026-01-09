import streamlit as st
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.text_splitter import CharacterTextSplitter
from langchain.docstore.document import Document

# Page configuration
st.set_page_config(page_title="Simple Retrieval QA", page_icon="🔍", layout="wide")

st.title("🔍 Simple Retrieval QA")
st.markdown("### Question answering over your documents")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.0, 0.1)
    chunk_size = st.slider("Chunk Size", 200, 1000, 500, 100)
    
    st.markdown("---")
    st.markdown("""
    **How it works:**
    1. Split documents into chunks
    2. Create embeddings
    3. Store in vector database
    4. Retrieve relevant chunks
    5. Answer questions
    """)

# Initialize session state
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "documents_loaded" not in st.session_state:
    st.session_state.documents_loaded = False

# Document input
st.subheader("📄 Step 1: Add Documents")
doc_input = st.text_area(
    "Enter your document text:",
    height=200,
    placeholder="Paste your document content here..."
)

if st.button("🔨 Build Knowledge Base", type="primary"):
    if not api_key:
        st.error("Please provide an OpenAI API key")
        st.stop()
    
    if not doc_input.strip():
        st.error("Please enter document text")
        st.stop()
    
    with st.spinner("Building knowledge base..."):
        try:
            # Split text
            text_splitter = CharacterTextSplitter(
                separator="\n",
                chunk_size=chunk_size,
                chunk_overlap=50
            )
            
            texts = text_splitter.split_text(doc_input)
            documents = [Document(page_content=t) for t in texts]
            
            # Create embeddings and vector store
            embeddings = OpenAIEmbeddings(api_key=api_key)
            vectorstore = FAISS.from_documents(documents, embeddings)
            
            # Store in session
            st.session_state.vectorstore = vectorstore
            st.session_state.documents_loaded = True
            st.session_state.api_key = api_key
            
            st.success(f"✅ Knowledge base built with {len(documents)} chunks!")
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Question answering
st.markdown("---")
st.subheader("❓ Step 2: Ask Questions")

if st.session_state.documents_loaded:
    st.info("✅ Knowledge base is ready!")
    
    question = st.text_input(
        "Enter your question:",
        placeholder="Ask a question about the documents..."
    )
    
    col1, col2 = st.columns([1, 3])
    with col1:
        k_docs = st.number_input("Retrieve top K documents:", 1, 10, 3)
    
    if st.button("🔍 Get Answer") and question:
        with st.spinner("Searching for answer..."):
            try:
                # Create QA chain
                llm = ChatOpenAI(
                    api_key=st.session_state.api_key,
                    temperature=temperature,
                    model="gpt-3.5-turbo"
                )
                
                qa_chain = RetrievalQA.from_chain_type(
                    llm=llm,
                    chain_type="stuff",
                    retriever=st.session_state.vectorstore.as_retriever(
                        search_kwargs={"k": k_docs}
                    ),
                    return_source_documents=True
                )
                
                # Get answer
                result = qa_chain({"query": question})
                
                # Display answer
                st.subheader("💡 Answer")
                st.success(result["result"])
                
                # Display source documents
                st.subheader("📚 Source Documents")
                for i, doc in enumerate(result["source_documents"]):
                    with st.expander(f"Source {i+1}"):
                        st.text(doc.page_content)
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
else:
    st.warning("⚠️ Please build the knowledge base first by adding documents above.")

# Example
with st.expander("📚 Load Example Document"):
    if st.button("Load Sample Document"):
        example = """LangChain is a framework for developing applications powered by language models. 
It enables applications that are context-aware, connecting language models to sources of context 
such as prompt instructions, few-shot examples, and content to ground its response in.

LangChain provides several key components:
- Models: Various LLM providers and model types
- Prompts: Prompt management and optimization
- Chains: Sequences of calls to models or other utilities
- Agents: LLMs making decisions about which actions to take
- Memory: Persisting state between chain or agent calls
- Indexes: Ways to structure documents for LLM interaction

The framework is designed to be modular and composable, allowing developers to use individual 
components or combine them to build complex applications. LangChain supports both Python and 
JavaScript implementations, making it accessible to a wide range of developers.

Common use cases include chatbots, question-answering systems, summarization tools, and 
autonomous agents that can interact with external tools and APIs."""
        
        st.session_state.example_doc = example
        st.rerun()

if hasattr(st.session_state, 'example_doc'):
    doc_input = st.session_state.example_doc
    del st.session_state.example_doc
