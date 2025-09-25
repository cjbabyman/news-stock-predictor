from transformers import pipeline

# Load FinBERT for financial sentiment analysis
sentiment_pipeline = pipeline("sentiment-analysis", model="ProsusAI/finbert")

def analyze_sentiment(news_list):
    results = []
    for news in news_list:
        sentiment = sentiment_pipeline(news)[0]
        results.append({"text": news, "label": sentiment["label"], "score": sentiment["score"]})
    return results
