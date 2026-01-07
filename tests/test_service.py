import pytest
from service import store_stock_data

def test_invalid_ticker(monkeypatch):
    def mock_fetch(*args, **kwargs):
        raise ValueError("Invalid ticker")

    monkeypatch.setattr("service.fetch_stock_data", mock_fetch)

    with pytest.raises(ValueError):
        store_stock_data("INVALID")