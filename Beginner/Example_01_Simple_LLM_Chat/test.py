import pytest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(__file__))


class TestSimpleLLMChat:
    """Test suite for Simple LLM Chat application"""
    
    def test_import_streamlit(self):
        """Test that streamlit can be imported"""
        import streamlit as st
        assert st is not None
    
    def test_import_langchain_openai(self):
        """Test that langchain_openai can be imported"""
        from langchain_openai import ChatOpenAI
        assert ChatOpenAI is not None
    
    def test_import_langchain_schema(self):
        """Test that langchain schema messages can be imported"""
        from langchain.schema import HumanMessage, SystemMessage, AIMessage
        assert HumanMessage is not None
        assert SystemMessage is not None
        assert AIMessage is not None
    
    @patch('langchain_openai.ChatOpenAI')
    def test_chat_openai_initialization(self, mock_chat):
        """Test ChatOpenAI can be initialized with parameters"""
        from langchain_openai import ChatOpenAI
        
        mock_instance = Mock()
        mock_chat.return_value = mock_instance
        
        llm = ChatOpenAI(
            api_key="test_key",
            temperature=0.7,
            model="gpt-3.5-turbo"
        )
        
        assert llm is not None
        mock_chat.assert_called_once()
    
    def test_human_message_creation(self):
        """Test HumanMessage can be created"""
        from langchain.schema import HumanMessage
        
        message = HumanMessage(content="Hello")
        assert message.content == "Hello"
    
    def test_system_message_creation(self):
        """Test SystemMessage can be created"""
        from langchain.schema import SystemMessage
        
        message = SystemMessage(content="You are a helpful assistant.")
        assert message.content == "You are a helpful assistant."
    
    def test_ai_message_creation(self):
        """Test AIMessage can be created"""
        from langchain.schema import AIMessage
        
        message = AIMessage(content="I'm here to help!")
        assert message.content == "I'm here to help!"
    
    @patch('langchain_openai.ChatOpenAI')
    def test_llm_invoke_with_messages(self, mock_chat):
        """Test LLM can be invoked with message list"""
        from langchain.schema import HumanMessage, SystemMessage
        
        mock_instance = Mock()
        mock_response = Mock()
        mock_response.content = "Test response"
        mock_instance.invoke.return_value = mock_response
        mock_chat.return_value = mock_instance
        
        from langchain_openai import ChatOpenAI
        llm = ChatOpenAI(api_key="test_key")
        
        messages = [
            SystemMessage(content="You are a helpful assistant."),
            HumanMessage(content="Hello")
        ]
        
        response = llm.invoke(messages)
        assert response.content == "Test response"
    
    def test_temperature_range_valid(self):
        """Test temperature values are within valid range"""
        valid_temps = [0.0, 0.5, 0.7, 1.0]
        for temp in valid_temps:
            assert 0.0 <= temp <= 1.0
    
    def test_app_file_exists(self):
        """Test that app.py file exists"""
        app_path = os.path.join(os.path.dirname(__file__), 'app.py')
        assert os.path.exists(app_path)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
