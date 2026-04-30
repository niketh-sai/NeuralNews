import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

st.set_page_config(
    page_title="NeuralNews",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 NeuralNews")
st.subheader("AI-powered news analysis platform")

st.markdown("---")

st.markdown("""
### Overview

NeuralNews analyzes news articles to extract meaningful insights and identify potential bias.

### Features

- Article summarization  
- Sentiment analysis  
- Bias detection and highlighting  
- Related topic suggestions  

### Usage

1. Navigate to **Dashboard**  
2. Enter a news article URL  
3. Run analysis to view results  
""")

st.info("Navigate using the sidebar to begin.")