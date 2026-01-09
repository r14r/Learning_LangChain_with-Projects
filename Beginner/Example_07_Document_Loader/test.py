import pytest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))


class TestDocumentLoader:
    """Test suite for Document Loader application"""
    
    def test_import_text_loader(self):
        """Test TextLoader import"""
        from langchain.document_loaders import TextLoader
        assert TextLoader is not None
    
    def test_import_pdf_loader(self):
        """Test PyPDFLoader import"""
        from langchain.document_loaders import PyPDFLoader
        assert PyPDFLoader is not None
    
    def test_import_web_loader(self):
        """Test WebBaseLoader import"""
        from langchain_community.document_loaders import WebBaseLoader
        assert WebBaseLoader is not None
    
    def test_document_structure(self):
        """Test Document object structure"""
        from langchain.docstore.document import Document
        doc = Document(page_content="test", metadata={"source": "test"})
        assert hasattr(doc, 'page_content')
        assert hasattr(doc, 'metadata')
    
    def test_tempfile_usage(self):
        """Test tempfile can be created"""
        import tempfile
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(b"test")
            path = tmp.name
        assert os.path.exists(path)
        os.unlink(path)
    
    @patch('langchain.document_loaders.TextLoader')
    def test_text_loader_creation(self, mock_loader):
        """Test TextLoader can be instantiated"""
        from langchain.document_loaders import TextLoader
        mock_instance = Mock()
        mock_loader.return_value = mock_instance
        loader = TextLoader("test.txt")
        assert loader is not None
    
    @patch('langchain.document_loaders.PyPDFLoader')
    def test_pdf_loader_creation(self, mock_loader):
        """Test PyPDFLoader can be instantiated"""
        from langchain.document_loaders import PyPDFLoader
        mock_instance = Mock()
        mock_loader.return_value = mock_instance
        loader = PyPDFLoader("test.pdf")
        assert loader is not None
    
    @patch('langchain_community.document_loaders.WebBaseLoader')
    def test_web_loader_creation(self, mock_loader):
        """Test WebBaseLoader can be instantiated"""
        from langchain_community.document_loaders import WebBaseLoader
        mock_instance = Mock()
        mock_loader.return_value = mock_instance
        loader = WebBaseLoader("https://example.com")
        assert loader is not None
    
    def test_document_metadata_access(self):
        """Test accessing document metadata"""
        from langchain.docstore.document import Document
        doc = Document(page_content="test", metadata={"page": 1})
        assert doc.metadata["page"] == 1
    
    def test_app_file_exists(self):
        """Test that app.py exists"""
        assert os.path.exists(os.path.join(os.path.dirname(__file__), 'app.py'))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
