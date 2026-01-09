# Text Summarization - Specifications

## Overview
An application that uses LangChain's summarization chains to condense long texts into concise summaries.

## What to Do
This application demonstrates text summarization using different chain types:
- **stuff**: Simple approach that sends all text at once
- **map_reduce**: Splits text, summarizes each chunk, then combines
- **refine**: Iteratively builds summary by refining with each chunk

## Inputs
1. **OpenAI API Key** (Required)
   - Type: String (password field)
   - Description: Valid OpenAI API key
   - Location: Sidebar

2. **Temperature** (Optional)
   - Type: Float
   - Range: 0.0 - 1.0
   - Default: 0.3
   - Description: Lower temperatures for more factual summaries

3. **Chain Type** (Required)
   - Type: Selection
   - Options: "map_reduce", "stuff", "refine"
   - Default: "map_reduce"
   - Description: Strategy for handling and summarizing text

4. **Text Input** (Required)
   - Type: String (text area)
   - Description: The text to be summarized
   - Can be any length

## Expected Outputs
1. **Summary**
   - Type: String
   - Description: Condensed version of the input text
   - Maintains key information and main points

2. **Statistics**
   - **Original Words**: Count of words in input text
   - **Summary Words**: Count of words in summary
   - **Compression**: Percentage reduction in length

## Features
- **Multiple Chain Types**: Choose different summarization strategies
- **Example Text**: Load sample article to test
- **Statistics Display**: See compression metrics
- **Configurable Temperature**: Adjust creativity vs. accuracy

## Technical Details
- **Model**: gpt-3.5-turbo
- **Text Splitter**: CharacterTextSplitter with 1000 char chunks
- **Chunk Overlap**: 200 characters for context preservation
- **Framework**: LangChain summarization chains

## Usage
1. Enter OpenAI API key in sidebar
2. Select desired chain type
3. Paste or type text to summarize
4. Click "Summarize" button
5. View summary and statistics
6. Optionally load example text to test

## Use Cases
- Summarizing articles and research papers
- Creating executive summaries
- Condensing meeting notes
- Extracting key points from documents
