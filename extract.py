import os
import logging
import requests
import pandas as pd
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential

load_dotenv(override=True)

API_URL = "https://api.coingecko.com/api/v3/coins/markets"


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=20))
def extract(per_page: int = 50) -> pd.DataFrame:
    api_key = os.getenv("COINGECKO_API_KEY")
    if not api_key:
        raise ValueError("COINGECKO_API_KEY is missing from .env")

    response = requests.get(
        API_URL,
        headers={"x-cg-demo-api-key": api_key},
        params={
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": per_page,
            "page": 1,
        },
        timeout=30,
    )
    response.raise_for_status()
    df = pd.DataFrame(response.json())
    logging.info("Extracted %d rows from CoinGecko", len(df))
    return df