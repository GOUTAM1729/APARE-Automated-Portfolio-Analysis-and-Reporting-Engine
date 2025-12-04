from apare.steps.fetch import fetch_data
from apare.steps.backtest import run_backtest
from apare.steps.analyze import analyze_metrics
from apare.steps.report import generate_report

# Map step types from YAML to Python functions
STEP_REGISTRY = {
    "fetch_data": fetch_data,
    "run_backtest": run_backtest,
    "analyze": analyze_metrics,
    "generate_report": generate_report,
}
