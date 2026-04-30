#Configuration File

import torch

# DEVICE CONFIG

DEVICE = 0 if torch.cuda.is_available() else -1

# MODEL CONFIGURATIONS

# Summarization Model
SUMMARIZER_MODEL = "facebook/bart-large-cnn"

# Sentiment Model
SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"

# Sentence-BERT Model
SIMILARITY_MODEL = "all-MiniLM-L6-v2"

# TEXT PROCESSING

MAX_CHUNK_SIZE = 1000
MAX_SUMMARY_CHUNKS = 3

# BIAS WORDS LIST

BIAS_WORDS = [
    "clearly", "obviously", "shocking", "undoubtedly",
    "allegedly", "massive", "disaster", "outrageous",
    "dramatic", "unbelievable", "huge", "crisis"
]

# DATABASE CONFIG

DB_PATH = "db/neuralnews.db"
# APP CONFIG

APP_TITLE = "NeuralNews: AI News Analyzer"