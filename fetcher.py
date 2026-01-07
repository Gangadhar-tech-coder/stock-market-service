import yfinance as yf

def fetch_stock_data(ticker: str):
    df = yf.download(ticker, period="5d", interval="1d")

    if df.empty:
        raise ValueError("Invalid ticker or no data returned")

    return df
