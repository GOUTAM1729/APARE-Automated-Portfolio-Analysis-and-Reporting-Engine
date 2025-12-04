# APARE - Automated Portfolio Analysis and Reporting Engine

APARE is a modular, workflow-driven Python engine designed to automate the process of investment portfolio analysis. It allows users to define custom workflows for fetching market data, running backtests, calculating performance metrics, and generating reports using simple YAML configuration files.

## 🚀 Features

- **Workflow-Driven**: Define your analysis pipeline using declarative YAML files.
- **Modular Architecture**: Easily extensible steps for data fetching, backtesting, analysis, and reporting.
- **High Performance**: Built with [Polars](https://pola.rs/) for fast data processing.
- **Market Data**: Integrated with [yfinance](https://github.com/ranaroussi/yfinance) for easy access to historical market data.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/GOUTAM1729/APARE-Automated-Portfolio-Analysis-and-Reporting-Engine.git
    cd APARE
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 🏃 Usage

The project comes with a default example workflow. To run it:

```bash
python main.py
```

This will execute the workflow defined in `workflows/example.yaml`, which typically involves:
1.  Fetching historical data for specified tickers.
2.  Running a "Buy & Hold" backtest.
3.  Calculating metrics like CAGR and Sharpe Ratio.
4.  Generating a summary report in `data/report.txt`.

## ⚙️ Configuration

Workflows are defined in YAML files (e.g., `workflows/example.yaml`). Here is an example structure:

```yaml
name: portfolio_test_longterm

steps:
  - type: fetch_data
    tickers: ["AAPL", "MSFT", "TSLA"]
    period: "5y"
    output: "data/raw.parquet"

  - type: run_backtest
    method: "simple_buy_hold"
    input: "data/raw.parquet"
    output: "data/backtest.json"

  - type: analyze
    metrics: ["CAGR", "Sharpe", "MaxDrawdown"]
    input: "data/backtest.json"
    output: "data/summary.json"

  - type: generate_report
    input: "data/summary.json"
    output: "data/report.txt"
```

## 📂 Project Structure

```
APARE/
├── apare/
│   ├── core/           # Core engine logic (workflow loader, registry)
│   └── steps/          # Implementation of individual workflow steps
├── workflows/          # YAML workflow definitions
├── data/               # Generated data and reports (ignored by git)
├── main.py             # Entry point
└── requirements.txt    # Project dependencies
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
