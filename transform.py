import pandas as pd

COLUMNS = {
    "id": "coin_id",
    "symbol": "symbol",
    "name": "name",
    "current_price": "price_usd",
    "market_cap": "market_cap",
    "total_volume": "volume_24h",
    "price_change_percentage_24h": "change_24h_pct",
}


def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df[list(COLUMNS)].rename(columns=COLUMNS).copy()

    df["symbol"] = df["symbol"].str.upper()
    df = df.dropna(subset=["price_usd"]).drop_duplicates("coin_id")

    # one snapshot time per run, rounded down to the hour
    df["snapshot_ts"] = pd.Timestamp.now("UTC").floor("h").tz_localize(None)

    df["trend"] = pd.cut(
        df["change_24h_pct"],
        bins=[-float("inf"), -2, 2, float("inf")],
        labels=["down", "flat", "up"],
    ).astype(object)

    return df.reset_index(drop=True)