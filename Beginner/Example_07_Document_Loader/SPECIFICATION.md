# Document Loader - Specifications

## Overview
Demonstrates loading documents from multiple sources using LangChain document loaders.

## What to Do
Shows how to load documents from:
1. Text files (.txt)
2. PDF files (.pdf)
3. Web pages (URLs)

## Inputs
**Tab 1 - Text File:**
- Text file upload (.txt format)

**Tab 2 - PDF File:**
- PDF file upload (.pdf format)

**Tab 3 - Web Page:**
- URL string

## Expected Outputs
- Document objects with page_content and metadata
- Statistics (pages, characters, words)
- Expandable view of each document/page

## Features
- Multiple loader types
- File upload handling
- Web scraping capability
- Metadata inspection
- Content statistics

## Technical Details
- TextLoader for plain text
- PyPDFLoader for PDFs
- WebBaseLoader for web pages
- Document object structure
- Temporary file handling

## Usage
1. Select tab for document type
2. Upload file or enter URL
3. Click load button
4. View extracted content
5. Inspect metadata
