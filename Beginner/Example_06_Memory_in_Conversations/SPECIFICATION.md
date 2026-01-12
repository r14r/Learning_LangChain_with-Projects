# Memory in Conversations - Specifications

## Overview
Demonstrates conversation memory to maintain context across multiple exchanges.

## What to Do
Creates a chatbot that remembers previous messages in the conversation using ConversationBufferMemory.

## Inputs
1. **OpenAI API Key** (Required)
2. **Temperature** (0.0-1.0, default: 0.7)
3. **Chat Messages** (User input)

## Expected Outputs
- Contextual responses that reference previous messages
- Maintained conversation history
- Memory buffer visualization

## Features
- Persistent conversation context
- Clear memory button
- Memory buffer inspection
- Natural multi-turn conversations

## Technical Details
- Uses ConversationBufferMemory
- ConversationChain for automatic memory integration
- Stores full conversation history

## Usage
1. Enter API key
2. Start chatting
3. Bot remembers context
4. View memory buffer
5. Clear when needed
