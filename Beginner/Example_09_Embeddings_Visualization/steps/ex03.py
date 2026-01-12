import streamlit as st
from langchain_openai import OpenAIEmbeddings
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.decomposition import PCA

# Page configuration
st.set_page_config(page_title="Embeddings Visualization", page_icon="🎨", layout="wide")

st.title("🎨 Embeddings Visualization")
st.markdown("### Visualize text embeddings in 2D/3D space")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter OpenAI API Key:", type="password")
    st.markdown("---")
    st.markdown("""
    **What are Embeddings?**
    
    Embeddings are numerical representations of text where similar meanings have similar vectors.
    """)

# Input texts
st.subheader("📝 Enter Texts to Embed")
col1, col2 = st.columns(2)

with col1:
    num_texts = st.number_input("Number of texts:", min_value=3, max_value=20, value=5)

texts = []
for i in range(num_texts):
    text = st.text_input(f"Text {i+1}:", key=f"text_{i}", placeholder=f"Enter text {i+1}")
    if text:
        texts.append(text)

# Visualization options
viz_type = st.radio("Visualization:", ["2D", "3D"], horizontal=True)

# Generate embeddings button
if st.button("🎨 Generate Embeddings", type="primary"):
    if not api_key:
        st.error("Please provide an OpenAI API key")
        st.stop()
    
    if len(texts) < 3:
        st.error("Please enter at least 3 texts")
        st.stop()
    
    with st.spinner("Generating embeddings..."):
        try:
            # Create embeddings
            embeddings_model = OpenAIEmbeddings(api_key=api_key)
            embeddings = embeddings_model.embed_documents(texts)
            
            # Convert to numpy array
            embeddings_array = np.array(embeddings)
            
            st.success(f"✅ Generated embeddings with shape: {embeddings_array.shape}")
            
            # Reduce dimensions for visualization
            if viz_type == "2D":
                pca = PCA(n_components=2)
                reduced = pca.fit_transform(embeddings_array)
                
                # Create DataFrame
                df = pd.DataFrame({
                    'x': reduced[:, 0],
                    'y': reduced[:, 1],
                    'text': texts,
                    'label': [f"Text {i+1}" for i in range(len(texts))]
                })
                
                # Plot
                fig = px.scatter(df, x='x', y='y', text='label', hover_data=['text'],
                               title='2D Embedding Visualization (PCA)',
                               width=800, height=600)
                fig.update_traces(textposition='top center', marker=dict(size=12))
                st.plotly_chart(fig, use_container_width=True)
                
                # Show variance explained
                st.info(f"Variance explained: {pca.explained_variance_ratio_.sum():.2%}")
                
            else:  # 3D
                pca = PCA(n_components=3)
                reduced = pca.fit_transform(embeddings_array)
                
                # Create DataFrame
                df = pd.DataFrame({
                    'x': reduced[:, 0],
                    'y': reduced[:, 1],
                    'z': reduced[:, 2],
                    'text': texts,
                    'label': [f"Text {i+1}" for i in range(len(texts))]
                })
                
                # Plot
                fig = px.scatter_3d(df, x='x', y='y', z='z', text='label', hover_data=['text'],
                                   title='3D Embedding Visualization (PCA)',
                                   width=800, height=600)
                fig.update_traces(marker=dict(size=8))
                st.plotly_chart(fig, use_container_width=True)
                
                # Show variance explained
                st.info(f"Variance explained: {pca.explained_variance_ratio_.sum():.2%}")
            
            # Show embedding data
            with st.expander("📊 View Raw Embeddings"):
                st.dataframe(pd.DataFrame(embeddings_array))
            
            # Calculate similarities
            with st.expander("🔗 Similarity Matrix"):
                # Cosine similarity
                from sklearn.metrics.pairwise import cosine_similarity
                similarities = cosine_similarity(embeddings_array)
                
                # Create heatmap
                fig = px.imshow(similarities,
                               labels=dict(x="Text", y="Text", color="Similarity"),
                               x=[f"Text {i+1}" for i in range(len(texts))],
                               y=[f"Text {i+1}" for i in range(len(texts))],
                               title="Cosine Similarity Matrix",
                               color_continuous_scale="RdBu_r")
                st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Load example
with st.expander("📚 Load Example Texts"):
    if st.button("Load Sample Texts"):
        st.session_state.example_texts = [
            "The cat sat on the mat",
            "A dog played in the park",
            "Python is a programming language",
            "JavaScript is used for web development",
            "Machine learning uses algorithms"
        ]
        st.rerun()

if hasattr(st.session_state, 'example_texts'):
    for i, text in enumerate(st.session_state.example_texts):
        st.session_state[f"text_{i}"] = text
    del st.session_state.example_texts
