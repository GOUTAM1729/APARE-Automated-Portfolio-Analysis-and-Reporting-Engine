import json
from pathlib import Path


def analyze_metrics(params: dict) -> None:
    input_path = Path(params["input"])
    output_path = Path(params["output"])
    metrics_requested = params.get("metrics", [])

    print(f"   → Analyzing backtest results from {input_path}")

    with open(input_path, "r") as f:
        data = json.load(f)

    # Support both old single-asset ('simple_return') and new portfolio ('portfolio_return')
    if "portfolio_return" in data:
        r = data["portfolio_return"]
    elif "simple_return" in data:
        r = data["simple_return"]
    else:
        raise KeyError("Neither 'portfolio_return' nor 'simple_return' found in backtest results")

    # Approximate years from number of points if available (assuming ~252 trading days/year)
    n_points = data.get("n_points") or data.get("n_days")
    if n_points:
        years = n_points / 252.0
    else:
        years = 1.0  # fallback

    metrics = {}

    if "CAGR" in metrics_requested:
        total_return = 1 + r
        if years > 0:
            cagr = total_return ** (1 / years) - 1
        else:
            cagr = r
        metrics["CAGR"] = cagr

    if "Sharpe" in metrics_requested:
        # Still a simplified Sharpe: return / assumed volatility
        assumed_vol = 0.15
        sharpe = r / assumed_vol if assumed_vol != 0 else 0.0
        metrics["Sharpe"] = sharpe

    if "MaxDrawdown" in metrics_requested:
        # Placeholder until we implement real drawdown calc
        metrics["MaxDrawdown"] = -0.12

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=4)

    print(f"   ✓ Metrics saved → {output_path}")
