import os
import requests
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def fetch_financial_news():
    """
    Fetches the latest financial news headlines related to Gold, Silver, Economy.
    Returns a list of strings (headlines).
    """
    if not NEWS_API_KEY or NEWS_API_KEY == "your_news_api_key_here":
        print("NEWS_API_KEY not configured properly.")
        return []

    try:
        url = f"https://newsapi.org/v2/everything?q=gold+silver+economy+inflation&sortBy=publishedAt&apiKey={NEWS_API_KEY}"
        res = requests.get(url, timeout=10)
        if res.status_code == 200:
            data = res.json()
            articles = data.get("articles", [])
            # Return the top 10 headlines
            headlines = [a.get("title") for a in articles[:10] if a.get("title")]
            return headlines if headlines else []
        else:
            print(f"NewsAPI Error {res.status_code}: {res.text}")
            return []
    except Exception as e:
        print(f"Error fetching from NewsAPI: {e}")
        return []
