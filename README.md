# LLM-Assisted Research Paper → Trading Strategy Skeleton

## Overview

This project provides a small tool that helps convert the abstract or methodology section of a trading / quantitative ML research paper into:

- A structured method specification (JSON) describing inputs, target, model type, horizon, evaluation metrics and more.
- A Python code skeleton for a trading strategy or ML pipeline that implements the high-level pieces (data loading, features, model scaffold, training, prediction) while leaving the actual logic to the developer.

The intent is to accelerate research-to-prototype workflows by letting an LLM extract the high-level method and produce a reusable code skeleton — not a complete backtesting system.

## Features

- Extract method specification from paper text (abstract/methodology).
- Generate a Python skeleton for the model/strategy from the method spec.
- Streamlit UI to paste paper text, view extracted spec, and display generated code.
- Simple CLI mode to run extraction and code generation from files.

## Tech stack

- Python 3.10+
- OpenAI Python SDK
- python-dotenv
- Streamlit
- pandas

## Setup

1. Create a virtual environment and activate it:

```bash
python -m venv venv
source venv/bin/activate
# Windows (PowerShell): venv\Scripts\Activate.ps1
# Windows (cmd): venv\Scripts\activate.bat
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy the env example and set your OpenAI key:

```bash
cp .env.example .env
# Edit .env and set OPENAI_API_KEY
```

4. Run the Streamlit app:

```bash
streamlit run src/app.py
```

## Usage example

Example paper text (short):

```
We propose a logistic regression model using daily OHLCV features and 10-day moving average crossovers to predict next-day direction for S&P 500 constituents. The model is trained on returns and evaluated with accuracy and Sharpe ratio. Entry when short MA crosses above long MA, exit on stop-loss or opposite crossover.
```

Example extracted method spec (abridged):

```json
{
  "task_type": "classification",
  "input_data": "daily OHLCV",
  "target": "next-day direction",
  "model_type": "logistic_regression",
  "universe": "S&P 500",
  "horizon": "1 day ahead",
  "main_features": ["10-day MA", "30-day MA", "returns"],
  "trading_logic": "Enter on 10>30 MA crossover, exit on stop-loss or opposite crossover",
  "evaluation_metrics": ["accuracy", "sharpe"]
}
```

Example generated skeleton snippet:

```python
import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    # load OHLCV csv
    return pd.read_csv(path, parse_dates=["date"])

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    # compute 10-day and 30-day moving averages here
    return df

class StrategyModel:
    def build_model(self):
        # set up logistic regression placeholder
        pass

    def train(self, X, y):
        # training procedure
        pass

    def predict(self, X):
        # return predictions
        pass
```

## Notes

- The generated code is intentionally a skeleton with clear comments where you should implement the real logic. It is not a runnable backtester.
- All LLM calls are routed through `src/llm_client.py` so you can swap providers or instrumentation later.

Enjoy — and treat outputs from LLMs as a starting point for careful development and validation.
