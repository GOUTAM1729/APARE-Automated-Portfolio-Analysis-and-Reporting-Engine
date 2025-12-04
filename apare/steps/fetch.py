import yfinance as yf
import polars as pl
from pathlib import Path


def fetch_data(params: dict) -> None:
    tickers = params["tickers"]
    period = params.get("period", "1y")
    output = params["output"]

    out_path = Path(output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # yfinance accepts a space-separated string for multiple tickers
    if isinstance(tickers, list):
        tickers_arg = " ".join(tickers)
    else:
        tickers_arg = tickers

    print(f"   → Fetching data for: {tickers_arg} (period={period})")

    df = yf.download(tickers_arg, period=period)

    # Move Date index to a column
    df = df.reset_index()

    # Convert to polars and save
    pl.from_pandas(df).write_parquet(out_path)

    print(f"   ✓ Data saved → {out_path}")
