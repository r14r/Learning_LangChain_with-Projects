# Text Splitter - Specifications

## Overview
Demonstrates various text splitting strategies for breaking long documents into chunks.

## What to Do
Shows three text splitter types:
1. **Character**: Splits on specific separator
2. **Recursive Character**: Tries multiple separators hierarchically
3. **Token**: Splits based on token count

## Inputs
1. **Splitter Type**: Character, Recursive Character, or Token
2. **Chunk Size**: 100-2000 characters (default: 500)
3. **Chunk Overlap**: 0-500 characters (default: 50)
4. **Text Input**: Long text to split

## Expected Outputs
- Array of text chunks
- Statistics:
  - Total chunks created
  - Average chunk size
  - Original text size
- Individual chunk preview

## Features
- Multiple splitter types
- Configurable chunk size and overlap
- Statistics dashboard
- Example text loader
- Expandable chunk view

## Technical Details
- CharacterTextSplitter: Simple splitting
- RecursiveCharacterTextSplitter: Hierarchical splitting
- TokenTextSplitter: Token-based (requires tiktoken)
- Overlap preserves context between chunks

## Usage
1. Select splitter type
2. Configure chunk size and overlap
3. Enter or load text
4. Click Split Text
5. View chunks and statistics
