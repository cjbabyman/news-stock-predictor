def simple_predict(sentiments):
    # crude rule: more positive news = bullish
    pos = sum(1 for s in sentiments if s["label"] == "positive")
    neg = sum(1 for s in sentiments if s["label"] == "negative")
    if pos > neg:
        return "BUY"
    elif neg > pos:
        return "SELL"
    return "HOLD"
