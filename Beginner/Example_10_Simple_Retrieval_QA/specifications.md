# Simple Retrieval QA - Specifications

## Overview
Build a question-answering system that retrieves relevant information from documents.

## What to Do
Demonstrates Retrieval-Augmented Generation (RAG):
1. Split documents into chunks
2. Create embeddings for chunks
3. Store in FAISS vector database
4. Retrieve relevant chunks for questions
5. Generate answers using LLM with context

## Inputs
1. **OpenAI API Key** (Required)
2. **Temperature**: 0.0-1.0 (default: 0.0 for factual)
3. **Chunk Size**: 200-1000 (default: 500)
4. **Document Text**: Content to query
5. **Question**: Query about the documents
6. **K Documents**: Number of chunks to retrieve (1-10)

## Expected Outputs
- Answer based on document content
- Source documents that were used
- Each source shows the relevant chunk

## Features
- Document chunking
- Vector store creation
- Semantic search
- Context-aware answering
- Source attribution
- Configurable retrieval

## Technical Details
- FAISS for vector storage
- OpenAIEmbeddings for vectors
- RetrievalQA chain
- CharacterTextSplitter
- Returns source documents

## Usage
1. Enter API key and configure
2. Paste document text
3. Build knowledge base
4. Ask questions
5. View answers with sources
