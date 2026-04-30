import streamlit as st
from utils.storage.db_handler import get_history

st.title("📜 History")

data = get_history()

for row in data:
    st.subheader(row[1])  # title
    st.write(f"Summary: {row[2]}")
    st.write(f"Sentiment: {row[3]}")
    st.write(f"Bias Score: {row[4]}")
    st.markdown("---")