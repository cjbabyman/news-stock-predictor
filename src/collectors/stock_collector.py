import yfinance as yf

def fetch_stock_data(ticker="AAPL", period="1d", interval="5m"):
    stock = yf.Ticker(ticker)
    return stock.history(period=period, interval=interval)
