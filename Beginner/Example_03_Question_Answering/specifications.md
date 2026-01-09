# Question Answering - Specifications

## Overview
A question-answering system that uses context-based reasoning to answer questions from provided text.

## What to Do
This application demonstrates basic question answering using LangChain:
- Accept context/information as input
- Process user questions about the context
- Generate accurate answers based only on provided context
- Handle cases where answers aren't in the context

## Inputs
1. **OpenAI API Key** (Required)
   - Type: String (password field)
   - Description: Valid OpenAI API key

2. **Temperature** (Optional)
   - Type: Float
   - Range: 0.0 - 1.0
   - Default: 0.0
   - Description: Set to 0.0 for factual answers

3. **Context** (Required)
   - Type: String (text area)
   - Description: Background information or text to query

4. **Question** (Required)
   - Type: String
   - Description: Question about the context

## Expected Outputs
1. **Answer**
   - Type: String
   - Description: Answer derived from context
   - Will indicate if answer not found in context

## Features
- Context-based answering
- Example context and question loader
- Clear error messages
- Factual response mode (low temperature)

## Technical Details
- **Model**: gpt-3.5-turbo
- **Chain Type**: LLMChain with custom prompt
- **Prompt Engineering**: Instructs model to stay within context

## Usage
1. Enter OpenAI API key
2. Provide context text
3. Ask question about context
4. View answer
