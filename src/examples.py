"""Example paper snippets and hand-crafted method specs for demos."""
EXAMPLE_PAPER_SNIPPETS = {
    "momentum_simple": (
        "A simple momentum strategy: compute 20-day returns and go long when the 20-day return "
        "is positive. Use daily OHLCV for a universe of large-cap US equities. Evaluate using annualized "
        "return and Sharpe ratio."
    ),

    "logistic_next_day": (
        "We use logistic regression on daily OHLCV and technical indicators (10-day MA, 30-day MA, RSI) "
        "to predict next-day up/down movement for S&P 500 constituents. Train on returns, evaluate with accuracy."
    ),

    "mean_reversion": (
        "Mean-reversion rule: when price deviates more than 2 standard deviations from a 20-day moving average, "
        "enter a contrarian position and exit when price returns within 1 STD. Use intraday 5-minute bars for BTCUSDT."
    ),
}

EXAMPLE_METHOD_SPECS = {
    "momentum_simple": {
        "task_type": "trading_rule",
        "input_data": "daily OHLCV",
        "target": "n/a",
        "model_type": "rule_based",
        "universe": "large-cap US equities",
        "horizon": "1 day",
        "main_features": ["20-day return"],
        "trading_logic": "Long when 20-day return > 0, exit next day or on stop-loss",
        "evaluation_metrics": ["annualized_return", "sharpe"],
    },

    "logistic_next_day": {
        "task_type": "classification",
        "input_data": "daily OHLCV + technical indicators",
        "target": "next-day direction",
        "model_type": "logistic_regression",
        "universe": "S&P 500",
        "horizon": "1 day ahead",
        "main_features": ["10-day MA", "30-day MA", "RSI", "returns"],
        "trading_logic": "Predict up/down; convert probabilities to signals with threshold",
        "evaluation_metrics": ["accuracy", "precision", "recall"],
    },

    "mean_reversion": {
        "task_type": "trading_rule",
        "input_data": "5-minute OHLCV",
        "target": "n/a",
        "model_type": "rule_based",
        "universe": "BTCUSDT",
        "horizon": "intraday",
        "main_features": ["20-period MA", "20-period STD", "z-score of price"],
        "trading_logic": "Enter contrarian when z-score > 2 or < -2, exit when |z| < 1",
        "evaluation_metrics": ["return_per_trade", "win_rate"],
    },
}
