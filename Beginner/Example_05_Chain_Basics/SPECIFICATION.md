# Chain Basics - Specifications

## Overview
Introduction to LangChain's chain concept for combining multiple operations.

## What to Do
Demonstrates three chain patterns:
1. **Simple Chain**: Single LLM call with prompt template
2. **Sequential Operations**: Multiple chains in sequence
3. **Chain Composition**: Combining outputs from multiple chains

## Inputs
1. **OpenAI API Key** (Required)
2. **Temperature** (0.0-1.0, default: 0.7)
3. **Content varies by tab**:
   - Tab 1: Topic for facts
   - Tab 2: Text to translate and formalize
   - Tab 3: Product name for marketing

## Expected Outputs
- **Simple Chain**: Three facts about topic
- **Sequential**: French translation then formal version
- **Composition**: Tagline and product description

## Features
- Three interactive examples
- Step-by-step visualization
- Educational info section
- Reusable chain patterns

## Technical Details
- LLMChain for basic operations
- Sequential execution
- Output passing between chains

## Usage
1. Select tab
2. Enter required input
3. Run chain
4. View results
