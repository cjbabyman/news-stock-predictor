import streamlit as st
from collectors.news_collector import fetch_news
from nlp.sentiment_model import analyze_sentiment
from prediction.predictor import simple_predict

st.title("📈 News-Driven Stock Predictor")

query = st.text_input("Search topic", "Tesla")
if st.button("Analyze"):
    news = fetch_news(query=query)
    sentiments = analyze_sentiment(news)
    decision = simple_predict(sentiments)

    st.subheader("Latest News")
    for s in sentiments:
        st.write(f"- {s['text']} ({s['label']} - {round(s['score'], 2)})")

    st.subheader("Prediction")
    st.metric("Trading Signal", decision)
