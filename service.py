from database import SessionLocal, Stock
from fetcher import fetch_stock_data

def store_stock_data(ticker: str):
    session = SessionLocal()
    df = fetch_stock_data(ticker)

    # yfinance returns datetime in index
    for index, row in df.iterrows():
        date = index.strftime("%Y-%m-%d")

        exists = session.query(Stock).filter_by(date=date).first()
        if exists:
            continue

        stock = Stock(
            date=date,
            open=float(row["Open"]),
            high=float(row["High"]),
            low=float(row["Low"]),
            close=float(row["Close"]),
            volume=int(row["Volume"]),
        )

        session.add(stock)

    session.commit()
    session.close()


def get_last():
    session = SessionLocal()
    result = session.query(Stock).order_by(Stock.date.desc()).first()
    session.close()
    return result


def get_history():
    session = SessionLocal()
    results = session.query(Stock).all()
    session.close()
    return results
