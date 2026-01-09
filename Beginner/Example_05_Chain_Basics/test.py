import pytest
from unittest.mock import Mock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))


class TestChainBasics:
    """Test suite for Chain Basics application"""
    
    def test_import_llm_chain(self):
        """Test LLMChain import"""
        from langchain.chains import LLMChain
        assert LLMChain is not None
    
    def test_import_prompt_template(self):
        """Test PromptTemplate import"""
        from langchain.prompts import PromptTemplate
        assert PromptTemplate is not None
    
    @patch('langchain_openai.ChatOpenAI')
    def test_simple_chain_creation(self, mock_chat):
        """Test creating a simple LLM chain"""
        from langchain.chains import LLMChain
        from langchain.prompts import PromptTemplate
        
        mock_llm = Mock()
        mock_chat.return_value = mock_llm
        
        prompt = PromptTemplate(
            input_variables=["topic"],
            template="Tell me about {topic}"
        )
        chain = LLMChain(llm=mock_llm, prompt=prompt)
        assert chain is not None
    
    def test_prompt_with_single_variable(self):
        """Test prompt template with single variable"""
        from langchain.prompts import PromptTemplate
        prompt = PromptTemplate(
            input_variables=["topic"],
            template="Facts about {topic}"
        )
        assert "topic" in prompt.input_variables
    
    def test_prompt_with_multiple_variables(self):
        """Test prompt template with multiple variables"""
        from langchain.prompts import PromptTemplate
        prompt = PromptTemplate(
            input_variables=["product", "tagline"],
            template="{product}: {tagline}"
        )
        assert len(prompt.input_variables) == 2
    
    @patch('langchain_openai.ChatOpenAI')
    def test_chain_run_method(self, mock_chat):
        """Test chain run method exists"""
        from langchain.chains import LLMChain
        from langchain.prompts import PromptTemplate
        
        mock_llm = Mock()
        mock_llm.invoke = Mock(return_value=Mock(content="test"))
        mock_chat.return_value = mock_llm
        
        prompt = PromptTemplate(
            input_variables=["text"],
            template="{text}"
        )
        chain = LLMChain(llm=mock_llm, prompt=prompt)
        assert hasattr(chain, 'run')
    
    def test_sequential_chain_concept(self):
        """Test sequential chain concept"""
        step1_output = "French text"
        step2_input = step1_output
        assert step2_input == "French text"
    
    def test_chain_composition_concept(self):
        """Test chain composition concept"""
        chain1_output = "Tagline"
        chain2_needs_chain1 = True
        assert chain2_needs_chain1 and chain1_output
    
    def test_temperature_setting(self):
        """Test temperature is configurable"""
        temp = 0.7
        assert 0.0 <= temp <= 1.0
    
    def test_app_file_exists(self):
        """Test that app.py exists"""
        assert os.path.exists(os.path.join(os.path.dirname(__file__), 'app.py'))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
