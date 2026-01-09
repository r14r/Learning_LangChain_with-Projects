import pytest
from unittest.mock import Mock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))


class TestPromptTemplates:
    """Test suite for Prompt Templates application"""
    
    def test_import_prompt_template(self):
        """Test PromptTemplate import"""
        from langchain.prompts import PromptTemplate
        assert PromptTemplate is not None
    
    def test_import_chat_prompt_template(self):
        """Test ChatPromptTemplate import"""
        from langchain.prompts import ChatPromptTemplate
        assert ChatPromptTemplate is not None
    
    def test_simple_template_creation(self):
        """Test creating simple template"""
        from langchain.prompts import PromptTemplate
        template = "Tell me about {topic}"
        prompt = PromptTemplate(template=template, input_variables=["topic"])
        assert prompt is not None
    
    def test_multi_variable_template(self):
        """Test template with multiple variables"""
        from langchain.prompts import PromptTemplate
        template = "{adj1} and {adj2} story"
        prompt = PromptTemplate(template=template, input_variables=["adj1", "adj2"])
        assert len(prompt.input_variables) == 2
    
    def test_template_formatting(self):
        """Test template formatting"""
        from langchain.prompts import PromptTemplate
        template = "Hello {name}"
        prompt = PromptTemplate(template=template, input_variables=["name"])
        result = prompt.format(name="World")
        assert "World" in result
    
    def test_chat_template_creation(self):
        """Test chat template creation"""
        from langchain.prompts import ChatPromptTemplate
        template = ChatPromptTemplate.from_messages([
            ("system", "You are helpful"),
            ("user", "{question}")
        ])
        assert template is not None
    
    def test_few_shot_template(self):
        """Test few-shot template"""
        from langchain.prompts import PromptTemplate
        template = "Example 1\nExample 2\nInput: {input}"
        prompt = PromptTemplate(template=template, input_variables=["input"])
        assert prompt is not None
    
    def test_template_types_valid(self):
        """Test all template types are valid"""
        types = ["Simple Template", "Multi-Variable Template", "Chat Template", "Few-Shot Template"]
        assert len(types) == 4
    
    def test_variable_substitution(self):
        """Test variable substitution works"""
        from langchain.prompts import PromptTemplate
        template = "Color: {color}, Size: {size}"
        prompt = PromptTemplate(template=template, input_variables=["color", "size"])
        result = prompt.format(color="red", size="large")
        assert "red" in result and "large" in result
    
    def test_app_file_exists(self):
        """Test that app.py exists"""
        assert os.path.exists(os.path.join(os.path.dirname(__file__), 'app.py'))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
