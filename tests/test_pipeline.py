from utils.scraping.scraper import fetch_article
from utils.nlp.summarizer import summarize_text


def test_pipeline(url=None):
    if not url:
        url = input("Enter URL: ")

    data = fetch_article(url)

    if "error" in data:
        print("Error:", data["error"])
        return

    summary = summarize_text(data["text"])

    print("\nTitle:", data["title"])
    print("\nSummary:")
    for s in summary:
        print("-", s)


if __name__ == "__main__":
    test_pipeline()