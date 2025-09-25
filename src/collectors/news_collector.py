import requests

API_KEY = "YOUR_NEWSAPI_KEY"

def fetch_news(query="stock market", language="en", page_size=10):
    url = f"https://newsapi.org/v2/everything?q={query}&language={language}&pageSize={page_size}&apiKey={API_KEY}"
    response = requests.get(url)
    data = response.json()
    return [article["title"] for article in data["articles"]]
