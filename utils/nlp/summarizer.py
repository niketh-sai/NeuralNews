from config.settings import (
    SUMMARIZER_MODEL,
    DEVICE,
    MAX_CHUNK_SIZE,
    MAX_SUMMARY_CHUNKS
)

# Do NOT load at import time — deferred to avoid atexit crash in Streamlit threads
summarizer = None


def get_summarizer():
    global summarizer
    if summarizer is None:
        from transformers import pipeline  # deferred import — avoids atexit crash in Streamlit threads
        summarizer = pipeline(
            "summarization",
            model=SUMMARIZER_MODEL,
            device=DEVICE,
        )
    return summarizer


def chunk_text(text, max_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(" ".join(current_chunk)) >= max_length:
            chunks.append(" ".join(current_chunk))
            current_chunk = []

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


def summarize_text(text: str):
    if not text or len(text.strip()) < 100:
        return ["Text too short to summarize."]

    summarizer_model = get_summarizer()

    chunks = chunk_text(text, MAX_CHUNK_SIZE)
    summaries = []

    for chunk in chunks[:MAX_SUMMARY_CHUNKS]:
        word_count = len(chunk.split())

        # BART requires the chunk to be longer than min_length in tokens — skip very short chunks
        if word_count < 30:
            continue

        # Scale min/max lengths to the actual chunk size to avoid BART errors
        max_len = min(130, max(60, word_count // 2))
        min_len = min(30, max(10, word_count // 5))

        try:
            result = summarizer_model(
                chunk,
                max_length=max_len,
                min_length=min_len,
                do_sample=False,
                truncation=True   # prevent token-overflow errors for long chunks
            )
            summaries.append(result[0]["summary_text"])
        except Exception as e:
            # Surface the real error so it's visible rather than silently failing
            summaries.append(f"[Error summarizing chunk: {e}]")
            continue

    if not summaries:
        return ["Article was too short or could not be chunked for summarization."]

    final_summary = " ".join(summaries)
    sentences = final_summary.replace("\n", " ").split(". ")

    bullets = [
        s.strip()
        for s in sentences
        if len(s.strip()) > 20
    ]

    return bullets[:5] if bullets else [final_summary]