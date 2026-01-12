# Agent with Tools - Specifications

## Overview
Demonstrates agents that can autonomously use tools to accomplish tasks.

## What to Do
- Create agent with access to multiple tools
- Agent decides which tools to use
- Tools include math, wikipedia, and optionally search

## Inputs
1. **OpenAI API Key** (Required)
2. **SerpAPI Key** (Optional for web search)
3. **Temperature**: 0.0-1.0
4. **Task**: Natural language task description

## Expected Outputs
- Agent's reasoning process
- Final answer/result
- Tool usage information

## Features
- Multiple tool integration
- Zero-shot ReAct agent
- Example tasks
- Error handling

## Technical Details
- Uses initialize_agent
- Zero-shot ReAct description type
- Tools: llm-math, wikipedia, serpapi

## Usage
1. Enter API key(s)
2. Describe task
3. Run agent
4. View results
