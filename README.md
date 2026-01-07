# Stock Market Data Service

## Overview
A Python FastAPI service that fetches stock OHLCV data using Yahoo Finance,
stores it locally in SQLite, and exposes it via REST APIs.

## Features
- Fetch stock data on demand
- Store data locally using SQLite
- REST APIs to fetch latest and historical data
- Unit tests with mocked external calls

## Architecture

The application is structured so that each module has a single responsibility:

fetcher.py handles communication with Yahoo Finance

service.py contains business logic such as validation, deduplication, and persistence

database.py manages SQLite schema and sessions

main.py defines API routes and HTTP concerns

tests/ contains unit tests for core logic

This separation ensures clarity and long-term maintainability. 

## Setup & Run

### 1. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the server
```bash
uvicorn main:app --reload
```

### 4. API Endpoints
- POST /fetch?ticker=TSLA
- GET /last
- GET /history

### 5. Run tests
```bash
pytest
```

## Assumptions & Limitations
- Single ticker at a time
- Daily interval data
- Not suitable for real trading
