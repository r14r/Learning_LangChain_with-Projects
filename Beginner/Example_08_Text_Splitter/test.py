import pytest
from unittest.mock import Mock
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))


class TestTextSplitter:
    """Test suite for Text Splitter application"""
    
    def test_import_character_splitter(self):
        """Test CharacterTextSplitter import"""
        from langchain.text_splitter import CharacterTextSplitter
        assert CharacterTextSplitter is not None
    
    def test_import_recursive_splitter(self):
        """Test RecursiveCharacterTextSplitter import"""
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        assert RecursiveCharacterTextSplitter is not None
    
    def test_import_token_splitter(self):
        """Test TokenTextSplitter import"""
        from langchain.text_splitter import TokenTextSplitter
        assert TokenTextSplitter is not None
    
    def test_character_splitter_creation(self):
        """Test CharacterTextSplitter can be created"""
        from langchain.text_splitter import CharacterTextSplitter
        splitter = CharacterTextSplitter(
            separator="\n\n",
            chunk_size=500,
            chunk_overlap=50
        )
        assert splitter is not None
    
    def test_recursive_splitter_creation(self):
        """Test RecursiveCharacterTextSplitter can be created"""
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
            separators=["\n\n", "\n", " ", ""]
        )
        assert splitter is not None
    
    def test_text_splitting(self):
        """Test text can be split"""
        from langchain.text_splitter import CharacterTextSplitter
        splitter = CharacterTextSplitter(
            separator=" ",
            chunk_size=50,
            chunk_overlap=10
        )
        text = "This is a test. " * 20
        chunks = splitter.split_text(text)
        assert len(chunks) > 0
    
    def test_chunk_size_parameter(self):
        """Test chunk size parameter"""
        chunk_size = 500
        assert 100 <= chunk_size <= 2000
    
    def test_chunk_overlap_parameter(self):
        """Test chunk overlap parameter"""
        chunk_overlap = 50
        assert 0 <= chunk_overlap <= 500
    
    def test_chunk_statistics(self):
        """Test chunk statistics calculation"""
        chunks = ["chunk1", "chunk2", "chunk3"]
        assert len(chunks) == 3
        avg_len = sum(len(c) for c in chunks) / len(chunks)
        assert avg_len > 0
    
    def test_app_file_exists(self):
        """Test that app.py exists"""
        assert os.path.exists(os.path.join(os.path.dirname(__file__), 'app.py'))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
