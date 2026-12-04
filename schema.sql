CREATE TABLE IF NOT EXISTS crypto_snapshots (
    coin_id TEXT,
    snapshot_ts TIMESTAMP,
    symbol TEXT,
    name TEXT,
    price_usd NUMERIC,
    market_cap NUMERIC,
    volume_24h NUMERIC,
    change_24h_pct NUMERIC,
    trend TEXT,
    PRIMARY KEY (coin_id, snapshot_ts)
);