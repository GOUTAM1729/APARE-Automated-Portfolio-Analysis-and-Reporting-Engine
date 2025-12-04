import polars as pl
import json
from pathlib import Path


def run_backtest(params: dict) -> None:
    input_path = Path(params["input"])
    output_path = Path(params["output"])
    method = params.get("method", "simple_buy_hold")

    print(f"   → Running backtest: {method} on {input_path}")

    df = pl.read_parquet(input_path)

    # Detect all close-like columns
    close_cols = [col for col in df.columns if "close" in col.lower()]

    if not close_cols:
        raise ValueError(f"No close price columns found in file. Columns: {df.columns}")

    print(f"   → Using {len(close_cols)} tickers:")
    print("      " + ", ".join(map(str, close_cols)))

    closes = df.select(close_cols).drop_nulls()

    # Normalize each series to start at 1.0
    normalized = closes / closes.row(0)[0]

    # Equal weight portfolio: Mean across columns PER ROW
    portfolio_series = normalized.mean_horizontal()

    initial = float(portfolio_series[0])
    final = float(portfolio_series[-1])
    portfolio_return = (final - initial) / initial

    result = {
        "method": method,
        "tickers": close_cols,
        "portfolio_initial_value": initial,
        "portfolio_final_value": final,
        "portfolio_return": float(portfolio_return),
        "num_assets": len(close_cols),
        "n_points": len(portfolio_series),
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(result, f, indent=4)

    print(f"   ✓ Portfolio backtest saved → {output_path}")
