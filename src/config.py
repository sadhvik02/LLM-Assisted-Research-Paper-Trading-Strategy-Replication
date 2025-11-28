"""Configuration for model defaults and settings."""
from typing import Dict

DEFAULT_MODEL = "gemini-2.0-flash"
DEFAULT_TEMPERATURE = 0.2
DEFAULT_MAX_TOKENS = 1024

def get_default_model_config() -> Dict[str, object]:
    """Return a dictionary with default model configuration values."""
    return {
        "model": DEFAULT_MODEL,
        "temperature": DEFAULT_TEMPERATURE,
        "max_tokens": DEFAULT_MAX_TOKENS,
    }
