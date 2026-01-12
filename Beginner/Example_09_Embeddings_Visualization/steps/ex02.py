import streamlit as st
from langchain_openai import OpenAIEmbeddings
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.decomposition import PCA

col1, col2 = st.columns(2)
texts = []
viz_type = st.radio("Visualization:", ["2D", "3D"], horizontal=True)

st.title("Example 09 Embeddings Visualization")
st.write("Step 2: Kernbausteine geladen.")
