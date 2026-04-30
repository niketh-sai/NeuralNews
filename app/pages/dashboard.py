import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from utils.scraping.scraper import fetch_article
from utils.nlp.summarizer import summarize_text
from utils.nlp.sentiment import analyze_sentiment
from utils.nlp.bias_detector import detect_bias
from utils.storage.db_handler import save_article

st.title("NeuralNews Dashboard")

url = st.text_input("Enter News URL")

if st.button("Analyze"):

    if not url:
        st.warning("Please enter a URL")
        st.stop()

    with st.spinner("Fetching and analyzing article..."):

        data = fetch_article(url)

        if "error" in data:
            st.error(data["error"])
            st.stop()

        text = data["text"]

        # ---------------- TITLE ----------------
        st.subheader("Title")
        st.write(data["title"])

        # ---------------- SUMMARY ----------------
        st.subheader("Summary")
        summary = summarize_text(text)
        for s in summary:
            st.markdown(f"• {s}")

        # ---------------- SENTIMENT ----------------
        st.subheader(" Sentiment Analysis")
        sentiment = analyze_sentiment(text)

        if sentiment["label"] == "POSITIVE":
            st.success(f" {sentiment['label']} ({sentiment['confidence']})")
        else:
            st.error(f" {sentiment['label']} ({sentiment['confidence']})")

        # ---------------- BIAS ----------------
        st.subheader(" Bias Highlighting")

        bias = detect_bias(text)

        st.write(f" Bias Score: **{bias['bias_score']}**")

        for sentence in bias["highlighted_text"]:
            st.markdown(sentence, unsafe_allow_html=True)

        # ---------------- SAVE ----------------
        save_article(
            data["title"],
            text,          
            summary,
            sentiment["label"],
            bias["bias_score"]
        )

        st.success(" Saved to history!")