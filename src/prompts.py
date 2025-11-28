"""Prompt templates for paper->spec and spec->code conversions."""
from typing import Tuple, Dict
import json


def build_paper_to_spec_prompt(paper_text: str) -> Tuple[str, str]:
    """Return (system_prompt, user_prompt) for extracting a JSON method spec.

    The assistant should return strict JSON only.
    """
    system_prompt = (
        "You are a quant research assistant. Read the user's research paper abstract or methodology "
        "text and extract the core method into a strict JSON specification. Only output valid JSON. "
        "Fields required: task_type, input_data, target, model_type, universe, horizon, main_features, "
        "trading_logic (optional), evaluation_metrics. Keep values concise."
    )

    user_prompt = (
        "Extract a JSON method specification from the following text. Respond with valid JSON only (no prose):\n\n"
        f"{paper_text}\n\n"
        "The JSON should include the following fields: task_type, input_data, target, model_type, universe, "
        "horizon, main_features (array), trading_logic (optional short string), evaluation_metrics (array)."
    )

    return system_prompt, user_prompt


def build_spec_to_code_prompt(method_spec: Dict) -> Tuple[str, str]:
    """Return (system_prompt, user_prompt) for generating a Python code skeleton.

    The assistant should return Python code only, no markdown.
    """
    system_prompt = (
        "You are a senior Python quantitative developer. Given a method specification, generate a Python "
        "code skeleton for a model/strategy. Include imports, functions/classes: load_data, build_features, "
        "build_model, train_model, predict/generate_signals. Do NOT create a full backtesting engine. "
        "Output valid Python code only, no markdown, and include comments indicating where to implement logic."
    )

    pretty_spec = json.dumps(method_spec, indent=2)
    user_prompt = (
        "Generate a Python code skeleton implementing the following method specification. "
        "The code should be runnable as a module but may contain placeholder `pass` or commented guidance where logic is required. "
        "Include type hints and short docstrings. Return only Python code.\n\n"
        f"Method spec:\n{pretty_spec}\n\n"
        "Keep the code beginner-friendly and ready for extension."
    )

    return system_prompt, user_prompt
