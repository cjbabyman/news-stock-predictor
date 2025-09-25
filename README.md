# 📰 News-Driven Stock Predictor

An AI-powered trading assistant that analyzes **real-time news headlines** and predicts **stock market movements**.  
This project combines **Natural Language Processing (FinBERT)** with **market data** to generate **buy/hold/sell signals**.

---

## 🚀 Features
- Collects real-time financial news using [NewsAPI](https://newsapi.org/).
- Runs **sentiment analysis** with FinBERT (finance-optimized BERT).
- Fetches market data via [Yahoo Finance](https://pypi.org/project/yfinance/).
- Generates trading signals (BUY / SELL / HOLD).
- Interactive dashboard built with **Streamlit**.

---

## ⚙️ Installation
```bash
git clone https://github.com/YOUR_USERNAME/news-stock-predictor.git
cd news-stock-predictor
pip install -r requirements.txt
```

---

## ▶️ Usage
Run the dashboard:
```bash
streamlit run src/dashboard/app.py
```

---

## 🧠 Tech Stack
- **Python**
- **Transformers / HuggingFace** (FinBERT)
- **yFinance**
- **Streamlit**

---

## 🎯 Roadmap
- [ ] Integrate Twitter & Reddit feeds
- [ ] Add ML models for price prediction
- [ ] Deploy to cloud (Heroku/Streamlit Cloud)
- [ ] Connect to broker API for automated trading
