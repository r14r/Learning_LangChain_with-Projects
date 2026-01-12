# Multi-Chain Application - Specifications

## Overview
Demonstrates combining multiple LangChain chains to create complex workflows with dependencies.

## What to Do
Creates a movie script generator using three sequential chains:
1. Generate movie title based on genre and theme
2. Create synopsis using title and theme
3. Write review based on title and synopsis

## Inputs
1. **OpenAI API Key** (Required)
2. **Temperature**: 0.0-1.0 (default: 0.7)
3. **Genre**: Sci-Fi, Comedy, Drama, Horror, Action
4. **Theme**: Movie theme/concept

## Expected Outputs
- Movie title
- Synopsis (2-3 sentences)
- Professional review (3-4 sentences)

## Features
- Sequential chain execution
- Output passing between chains
- Named variables and outputs
- Educational information

## Technical Details
- Uses SequentialChain for multi-step workflow
- Each chain has specific output_key
- Chains share variables through named outputs
- LLMChain for each generation step

## Usage
1. Enter API key
2. Select genre
3. Enter theme
4. Generate concept
5. View all outputs
