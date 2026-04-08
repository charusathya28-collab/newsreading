from fastapi import FastAPI
import requests
from transformers import pipeline

app = FastAPI()

API_KEY = "YOUR_API_KEY"
summarizer = pipeline("summarization")

def fetch_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={API_KEY}"
    return requests.get(url).json()["articles"]

def summarize(text, length=80):
    return summarizer(text, max_length=length, min_length=30)[0]['summary_text']

@app.get("/news")
def get_news(topic: str = "technology"):
    articles = fetch_news()
    results = []

    for article in articles:
        if topic.lower() in (article["title"] or "").lower():
            content = article["content"] or article["description"] or ""
            if content:
                summary = summarize(content)
                results.append({
                    "title": article["title"],
                    "summary": summary
                })

    return results[:5]