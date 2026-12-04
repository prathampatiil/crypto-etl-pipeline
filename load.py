import os
import logging
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv(override=True)

UPSERT_SQL = """
INSERT INTO crypto_snapshots
    (coin_id, snapshot_ts, symbol, name, price_usd,
     market_cap, volume_24h, change_24h_pct, trend)
SELECT coin_id, snapshot_ts, symbol, name, price_usd,
       market_cap, volume_24h, change_24h_pct, trend
FROM stg_crypto
ON CONFLICT (coin_id, snapshot_ts) DO NOTHING;
"""


def load(df: pd.DataFrame, db_url: str | None = None) -> int:
    """Load a DataFrame via a staging table. Returns rows newly inserted."""
    engine = create_engine(db_url or os.getenv("DB_URL"))

    # one transaction: if anything fails, nothing is committed
    with engine.begin() as conn:
        df.to_sql("stg_crypto", conn, if_exists="replace", index=False)
        before = conn.execute(text("SELECT COUNT(*) FROM crypto_snapshots")).scalar()
        conn.execute(text(UPSERT_SQL))
        after = conn.execute(text("SELECT COUNT(*) FROM crypto_snapshots")).scalar()

    inserted = after - before
    logging.info("Loaded %d new rows (%d skipped as duplicates)",
                 inserted, len(df) - inserted)
    return inserted