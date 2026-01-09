import streamlit as st
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain_community.document_loaders import WebBaseLoader
import tempfile
import os

# Page configuration
st.set_page_config(page_title="Document Loader", page_icon="📂", layout="wide")

st.title("📂 Document Loader")
st.markdown("### Load documents from various sources")

# Tabs for different loader types
tab1, tab2, tab3 = st.tabs(["📄 Text File", "📕 PDF File", "🌐 Web Page"])

with tab1:
    st.subheader("Load Text File")
    st.markdown("Upload a .txt file to load its content")
    
    text_file = st.file_uploader("Choose a text file", type=['txt'], key="text_upload")
    
    if text_file and st.button("Load Text File", key="load_text"):
        try:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix='.txt', mode='wb') as tmp_file:
                tmp_file.write(text_file.getvalue())
                tmp_path = tmp_file.name
            
            # Load document
            loader = TextLoader(tmp_path)
            documents = loader.load()
            
            # Display results
            st.success(f"✅ Loaded {len(documents)} document(s)")
            
            for i, doc in enumerate(documents):
                with st.expander(f"Document {i+1}"):
                    st.text_area("Content", doc.page_content, height=300)
                    st.json(doc.metadata)
            
            # Cleanup
            os.unlink(tmp_path)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

with tab2:
    st.subheader("Load PDF File")
    st.markdown("Upload a PDF file to extract its content")
    
    pdf_file = st.file_uploader("Choose a PDF file", type=['pdf'], key="pdf_upload")
    
    if pdf_file and st.button("Load PDF File", key="load_pdf"):
        try:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf', mode='wb') as tmp_file:
                tmp_file.write(pdf_file.getvalue())
                tmp_path = tmp_file.name
            
            # Load PDF
            loader = PyPDFLoader(tmp_path)
            documents = loader.load()
            
            # Display results
            st.success(f"✅ Loaded {len(documents)} page(s)")
            
            # Show statistics
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total Pages", len(documents))
            with col2:
                total_chars = sum(len(doc.page_content) for doc in documents)
                st.metric("Total Characters", total_chars)
            
            # Display pages
            for i, doc in enumerate(documents):
                with st.expander(f"Page {i+1}"):
                    st.text_area("Content", doc.page_content, height=200, key=f"pdf_{i}")
                    st.json(doc.metadata)
            
            # Cleanup
            os.unlink(tmp_path)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.info("Make sure pypdf is installed: pip install pypdf")

with tab3:
    st.subheader("Load Web Page")
    st.markdown("Enter a URL to load web page content")
    
    url = st.text_input("Enter URL:", placeholder="https://example.com")
    
    if url and st.button("Load Web Page", key="load_web"):
        try:
            with st.spinner("Loading web page..."):
                loader = WebBaseLoader(url)
                documents = loader.load()
                
                st.success(f"✅ Loaded {len(documents)} document(s)")
                
                for i, doc in enumerate(documents):
                    with st.expander(f"Document {i+1}"):
                        st.text_area("Content", doc.page_content[:5000], height=300, key=f"web_{i}")
                        st.json(doc.metadata)
                        
                        # Show statistics
                        st.markdown("### Statistics")
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Characters", len(doc.page_content))
                        with col2:
                            st.metric("Words", len(doc.page_content.split()))
        
        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.info("Make sure beautifulsoup4 is installed: pip install beautifulsoup4")

# Information
with st.expander("ℹ️ About Document Loaders"):
    st.markdown("""
    **Document Loaders** in LangChain help you load data from various sources:
    
    - **TextLoader**: Plain text files (.txt)
    - **PyPDFLoader**: PDF documents
    - **WebBaseLoader**: Web pages
    - And many more (CSV, JSON, Word, etc.)
    
    Each loader returns Document objects with:
    - **page_content**: The actual text
    - **metadata**: Information about the document (source, page number, etc.)
    """)
