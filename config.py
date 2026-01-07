import os

DATABASE_PATH = os.getenv("DATABASE_PATH", "stocks.db")
DEFAULT_TICKER = os.getenv("DEFAULT_TICKER", "TSLA")