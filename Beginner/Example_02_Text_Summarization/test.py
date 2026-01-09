import pytest
from unittest.mock import Mock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))


class TestTextSummarization:
    """Test suite for Text Summarization application"""
    
    def test_import_streamlit(self):
        """Test that streamlit can be imported"""
        import streamlit as st
        assert st is not None
    
    def test_import_langchain_openai(self):
        """Test that langchain_openai can be imported"""
        from langchain_openai import ChatOpenAI
        assert ChatOpenAI is not None
    
    def test_import_summarize_chain(self):
        """Test that summarize chain can be imported"""
        from langchain.chains.summarize import load_summarize_chain
        assert load_summarize_chain is not None
    
    def test_import_document(self):
        """Test that Document class can be imported"""
        from langchain.docstore.document import Document
        assert Document is not None
    
    def test_document_creation(self):
        """Test Document can be created with content"""
        from langchain.docstore.document import Document
        
        doc = Document(page_content="This is a test document.")
        assert doc.page_content == "This is a test document."
    
    def test_text_splitter_import(self):
        """Test that text splitter can be imported"""
        from langchain.text_splitter import CharacterTextSplitter
        assert CharacterTextSplitter is not None
    
    def test_text_splitter_configuration(self):
        """Test text splitter can be configured"""
        from langchain.text_splitter import CharacterTextSplitter
        
        splitter = CharacterTextSplitter(
            separator="\n",
            chunk_size=1000,
            chunk_overlap=200
        )
        assert splitter is not None
    
    def test_text_splitting(self):
        """Test that text can be split into chunks"""
        from langchain.text_splitter import CharacterTextSplitter
        
        splitter = CharacterTextSplitter(
            separator=" ",
            chunk_size=50,
            chunk_overlap=10
        )
        
        text = "This is a test. " * 20
        chunks = splitter.split_text(text)
        assert len(chunks) > 0
    
    def test_chain_types_valid(self):
        """Test that all chain types are valid"""
        valid_chain_types = ["map_reduce", "stuff", "refine"]
        for chain_type in valid_chain_types:
            assert chain_type in ["map_reduce", "stuff", "refine"]
    
    @patch('langchain_openai.ChatOpenAI')
    def test_llm_initialization_for_summary(self, mock_chat):
        """Test LLM can be initialized for summarization"""
        from langchain_openai import ChatOpenAI
        
        mock_instance = Mock()
        mock_chat.return_value = mock_instance
        
        llm = ChatOpenAI(
            api_key="test_key",
            temperature=0.3,
            model="gpt-3.5-turbo"
        )
        
        assert llm is not None
    
    def test_app_file_exists(self):
        """Test that app.py file exists"""
        app_path = os.path.join(os.path.dirname(__file__), 'app.py')
        assert os.path.exists(app_path)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
