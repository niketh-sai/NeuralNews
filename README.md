# NeuralNews: AI News Summarizer and Bias Detection System

NeuralNews is an AI-powered application that analyzes news articles by extracting content from a URL and processing it through multiple Natural Language Processing (NLP) components. The system generates concise summaries, detects sentiment, and identifies potentially biased language within the article.

---

## Overview

The application allows users to input a news article URL and receive structured insights, including:

- A concise bullet-point summary of the article
- Sentiment classification (positive or negative)
- Detection and highlighting of biased language
- Storage of analyzed articles for future reference

---

## Features

- Automatic article extraction using web scraping
- Text summarization using transformer-based models
- Sentiment analysis using pre-trained NLP models
- Bias detection with highlighted output
- History tracking using a local SQLite database
- Modular and extensible architecture

---

## Architecture

The system follows a modular pipeline:

1. URL input from user
2. Article content extraction using BeautifulSoup
3. Text processing through:
   - Summarization model (BART)
   - Sentiment classification model (DistilBERT)
   - Rule-based bias detection
4. Results displayed in a Streamlit interface
5. Data stored in SQLite database

---

## Project Structure
NeuralNews/
│
├── app/ # Streamlit UI
│ ├── main.py
│ └── pages/
│ ├── dashboard.py
│ └── history.py
│
├── utils/ # Core logic
│ ├── scraping/
│ ├── nlp/
│ └── storage/
│
├── db/ # Database connection and schema
├── config/ # Configuration settings
├── scripts/ # Utility scripts
├── tests/ # Testing pipeline
│
├── requirements.txt
└── README.md

---

## Installation

Clone the repository:

```bash
git clone https://github.com/niketh-sai/NeuralNews.git
cd NeuralNews
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/main.py
