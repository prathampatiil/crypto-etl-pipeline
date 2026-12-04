import pandas as pd
from transform import transform


def sample_df():
    return pd.DataFrame({
        "id": ["bitcoin", "ethereum", "bitcoin", "badcoin"],
        "symbol": ["btc", "eth", "btc", "bad"],
        "name": ["Bitcoin", "Ethereum", "Bitcoin", "Bad"],
        "current_price": [100.0, 50.0, 100.0, None],
        "market_cap": [1000, 500, 1000, 1],
        "total_volume": [10, 5, 10, 1],
        "price_change_percentage_24h": [5.0, -5.0, 5.0, 0.0],
    })


def test_removes_duplicates_and_null_prices():
    out = transform(sample_df())
    assert len(out) == 2
    assert out["price_usd"].notna().all()


def test_symbol_is_uppercase():
    out = transform(sample_df())
    assert set(out["symbol"]) == {"BTC", "ETH"}


def test_trend_labels():
    out = transform(sample_df()).set_index("coin_id")
    assert out.loc["bitcoin", "trend"] == "up"
    assert out.loc["ethereum", "trend"] == "down"


def test_snapshot_ts_added():
    out = transform(sample_df())
    assert "snapshot_ts" in out.columns
    assert out["snapshot_ts"].nunique() == 1