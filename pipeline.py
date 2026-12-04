import logging
import pandas as pd
from extract import extract
from transform import transform
from load import load

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("etl.log"), logging.StreamHandler()],
)


def check_quality(df: pd.DataFrame) -> None:
    """Raise if the data looks wrong, so bad data never reaches the database."""
    if df.empty:
        raise ValueError("Quality check failed: no rows after transform")
    if not (df["price_usd"] > 0).all():
        raise ValueError("Quality check failed: non-positive price found")
    if df["coin_id"].duplicated().any():
        raise ValueError("Quality check failed: duplicate coin_id")
    if df[["coin_id", "symbol", "snapshot_ts"]].isna().any().any():
        raise ValueError("Quality check failed: nulls in key columns")


def run() -> None:
    logging.info("Pipeline started")
    raw = extract()
    clean = transform(raw)
    check_quality(clean)
    load(clean)
    logging.info("Pipeline finished")


if __name__ == "__main__":
    try:
        run()
    except Exception:
        logging.exception("Pipeline failed")
        raise