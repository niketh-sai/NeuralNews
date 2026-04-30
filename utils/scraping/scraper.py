import requests
from readability import Document
from bs4 import BeautifulSoup
from newspaper import Article


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def fetch_article(url: str) -> dict:

    # ---------------------------
    # METHOD 1: newspaper3k
    # ---------------------------
    try:
        article = Article(url)
        article.download()
        article.parse()

        if article.text and len(article.text.split()) > 200:
            return {
                "title": article.title,
                "text": article.text,
                "word_count": len(article.text.split())
            }
    except:
        pass

    # ---------------------------
    # METHOD 2: readability-lxml (🔥 BEST fallback)
    # ---------------------------
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        doc = Document(response.text)
        html = doc.summary()

        soup = BeautifulSoup(html, "html.parser")
        paragraphs = soup.find_all("p")

        text = " ".join([
            p.get_text().strip()
            for p in paragraphs
            if len(p.get_text()) > 30
        ])

        if text and len(text.split()) > 200:
            return {
                "title": doc.title(),
                "text": text,
                "word_count": len(text.split())
            }
    except:
        pass

    # ---------------------------
    # METHOD 3: fallback (basic)
    # ---------------------------
    try:
        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")

        text = " ".join([
            p.get_text().strip()
            for p in paragraphs
            if len(p.get_text()) > 50
        ])
    except:
        return {"error": "Failed to extract article"}

    if not text:
        return {"error": "Could not extract meaningful content"}

    return {
        "title": "Fallback Extraction",
        "text": text,
        "word_count": len(text.split())
    }