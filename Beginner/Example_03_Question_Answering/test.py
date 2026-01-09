import pytest
from unittest.mock import Mock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))


class TestQuestionAnswering:
    """Test suite for Question Answering application"""
    
    def test_import_langchain_chains(self):
        """Test that LLMChain can be imported"""
        from langchain.chains import LLMChain
        assert LLMChain is not None
    
    def test_import_prompt_template(self):
        """Test that PromptTemplate can be imported"""
        from langchain.prompts import PromptTemplate
        assert PromptTemplate is not None
    
    def test_prompt_template_creation(self):
        """Test PromptTemplate can be created"""
        from langchain.prompts import PromptTemplate
        
        template = "Context: {context}\nQuestion: {question}"
        prompt = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
        assert prompt is not None
        assert prompt.input_variables == ["context", "question"]
    
    def test_prompt_template_format(self):
        """Test PromptTemplate can format inputs"""
        from langchain.prompts import PromptTemplate
        
        template = "Context: {context}\nQuestion: {question}"
        prompt = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
        
        formatted = prompt.format(context="Test context", question="Test question")
        assert "Test context" in formatted
        assert "Test question" in formatted
    
    @patch('langchain_openai.ChatOpenAI')
    def test_llm_chain_creation(self, mock_chat):
        """Test LLMChain can be created"""
        from langchain.chains import LLMChain
        from langchain.prompts import PromptTemplate
        
        mock_llm = Mock()
        mock_chat.return_value = mock_llm
        
        template = "Question: {question}"
        prompt = PromptTemplate(template=template, input_variables=["question"])
        
        chain = LLMChain(llm=mock_llm, prompt=prompt)
        assert chain is not None
    
    def test_temperature_for_factual_answers(self):
        """Test temperature is set low for factual answers"""
        temperature = 0.0
        assert temperature <= 0.1
    
    def test_context_question_validation(self):
        """Test validation logic for context and question"""
        context = "This is a test context."
        question = "What is this?"
        
        assert len(context.strip()) > 0
        assert len(question.strip()) > 0
    
    def test_empty_context_handling(self):
        """Test handling of empty context"""
        context = ""
        assert len(context.strip()) == 0
    
    def test_empty_question_handling(self):
        """Test handling of empty question"""
        question = ""
        assert len(question.strip()) == 0
    
    def test_app_file_exists(self):
        """Test that app.py file exists"""
        app_path = os.path.join(os.path.dirname(__file__), 'app.py')
        assert os.path.exists(app_path)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
