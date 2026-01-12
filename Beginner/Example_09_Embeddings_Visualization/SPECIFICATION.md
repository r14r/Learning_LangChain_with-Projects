# Embeddings Visualization - Specifications

## Overview
Visualize text embeddings in 2D or 3D space to understand semantic relationships.

## What to Do
- Generate embeddings for multiple texts
- Reduce dimensions using PCA
- Visualize in 2D or 3D scatter plots
- Show similarity matrix

## Inputs
1. **OpenAI API Key** (Required)
2. **Number of texts**: 3-20 (default: 5)
3. **Text inputs**: Multiple text strings
4. **Visualization type**: 2D or 3D

## Expected Outputs
- Interactive scatter plot (2D or 3D)
- Raw embeddings table
- Cosine similarity heatmap
- Variance explained metric

## Features
- OpenAI embeddings generation
- PCA dimensionality reduction
- Interactive Plotly visualizations
- Similarity matrix calculation
- Example texts loader

## Technical Details
- Uses OpenAIEmbeddings
- PCA for dimension reduction
- Cosine similarity for relationships
- Plotly for interactive charts
- scikit-learn for ML operations

## Usage
1. Enter API key
2. Specify number of texts
3. Enter text strings
4. Select 2D or 3D visualization
5. Generate embeddings
6. Explore visualizations
