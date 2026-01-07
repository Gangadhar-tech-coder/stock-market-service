from fastapi import FastAPI, HTTPException
from service import store_stock_data, get_last, get_history

app = FastAPI(title="Stock Data Service")

@app.post("/fetch")
def fetch(ticker: str):
    try:
        store_stock_data(ticker)
        return {"message": f"Data fetched for {ticker}"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/last")
def last():
    data = get_last()
    if not data:
        return {}
    return data.__dict__

@app.get("/history")
def history():
    return [row.__dict__ for row in get_history()]