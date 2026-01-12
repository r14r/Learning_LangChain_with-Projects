# Simple LLM Chat - Specifications

## Overview
A basic chatbot application using LangChain and OpenAI to demonstrate simple conversation capabilities.

## What to Do
This application creates a simple chat interface where users can have conversations with an AI assistant. It demonstrates:
- Basic LangChain setup with OpenAI
- Chat message handling
- Session state management in Streamlit
- System and user message construction

## Inputs
1. **OpenAI API Key** (Required)
   - Type: String (password field)
   - Description: Valid OpenAI API key for authentication
   - Location: Sidebar

2. **Temperature** (Optional)
   - Type: Float
   - Range: 0.0 - 1.0
   - Default: 0.7
   - Description: Controls randomness in responses (lower = more focused, higher = more creative)

3. **User Message** (Required)
   - Type: String
   - Description: The message/question from the user
   - Location: Chat input at bottom of page

## Expected Outputs
1. **Chat Interface**
   - Displays conversation history with user and assistant messages
   - Each message is shown in appropriate chat bubbles

2. **AI Responses**
   - Type: String
   - Description: Generated responses from the OpenAI model based on conversation context
   - Maintains conversation context from previous messages

3. **Error Messages**
   - Displayed when API key is missing
   - Displayed when API calls fail

## Features
- **Conversation Memory**: Maintains chat history within the session
- **Clear Chat**: Button to reset conversation history
- **Configurable Temperature**: Adjust response creativity
- **Real-time Chat**: Immediate response display

## Technical Details
- **Model**: gpt-3.5-turbo
- **Framework**: LangChain
- **UI**: Streamlit
- **Message Types**: SystemMessage, HumanMessage, AIMessage

## Usage
1. Enter your OpenAI API key in the sidebar
2. Optionally adjust the temperature setting
3. Type your message in the chat input
4. View the AI's response
5. Continue the conversation naturally
6. Click "Clear Chat History" to start fresh
