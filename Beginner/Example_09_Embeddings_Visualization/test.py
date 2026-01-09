import pytest
from unittest.mock import Mock, patch
import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))


class TestEmbeddingsVisualization:
    """Test suite for Embeddings Visualization application"""
    
    def test_import_openai_embeddings(self):
        """Test OpenAIEmbeddings import"""
        from langchain_openai import OpenAIEmbeddings
        assert OpenAIEmbeddings is not None
    
    def test_import_numpy(self):
        """Test numpy import"""
        import numpy as np
        assert np is not None
    
    def test_import_pandas(self):
        """Test pandas import"""
        import pandas as pd
        assert pd is not None
    
    def test_import_plotly(self):
        """Test plotly import"""
        import plotly.express as px
        assert px is not None
    
    def test_import_pca(self):
        """Test PCA import"""
        from sklearn.decomposition import PCA
        assert PCA is not None
    
    def test_pca_2d_reduction(self):
        """Test PCA can reduce to 2D"""
        from sklearn.decomposition import PCA
        # Create sample data
        data = np.random.rand(10, 100)
        pca = PCA(n_components=2)
        reduced = pca.fit_transform(data)
        assert reduced.shape == (10, 2)
    
    def test_pca_3d_reduction(self):
        """Test PCA can reduce to 3D"""
        from sklearn.decomposition import PCA
        data = np.random.rand(10, 100)
        pca = PCA(n_components=3)
        reduced = pca.fit_transform(data)
        assert reduced.shape == (10, 3)
    
    def test_cosine_similarity(self):
        """Test cosine similarity calculation"""
        from sklearn.metrics.pairwise import cosine_similarity
        vectors = np.array([[1, 0], [0, 1], [1, 1]])
        similarities = cosine_similarity(vectors)
        assert similarities.shape == (3, 3)
    
    @patch('langchain_openai.OpenAIEmbeddings')
    def test_embeddings_creation(self, mock_embeddings):
        """Test embeddings can be created"""
        from langchain_openai import OpenAIEmbeddings
        mock_instance = Mock()
        mock_embeddings.return_value = mock_instance
        embedder = OpenAIEmbeddings(api_key="test")
        assert embedder is not None
    
    def test_app_file_exists(self):
        """Test that app.py exists"""
        assert os.path.exists(os.path.join(os.path.dirname(__file__), 'app.py'))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
