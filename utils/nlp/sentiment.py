from config.settings import SENTIMENT_MODEL, DEVICE


sentiment_model = None


def get_sentiment_model():
    global sentiment_model
    if sentiment_model is None:
        from transformers import pipeline  # deferred import — avoids atexit crash in Streamlit threads
        sentiment_model = pipeline(
            "sentiment-analysis",
            model=SENTIMENT_MODEL,
            device=DEVICE
        )
    return sentiment_model


def analyze_sentiment(text: str):
    """
    Analyze sentiment of article
    """

    try:
        model = get_sentiment_model()  # 🔥 load only when needed

        result = model(text[:512])[0]

        return {
            "label": result["label"],
            "confidence": round(result["score"], 3)
        }

    except Exception as e:
        return {
            "label": "ERROR",
            "confidence": 0,
            "error": str(e)
        }