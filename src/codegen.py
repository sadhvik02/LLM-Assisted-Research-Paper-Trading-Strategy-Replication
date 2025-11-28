"""Generate Python code skeleton from a method specification using the LLM."""
from typing import Dict
import os
import sys

# Ensure current dir is in path for imports
if __name__ != '__main__' and os.path.dirname(__file__) not in sys.path:
    sys.path.insert(0, os.path.dirname(__file__))

import llm_client
import prompts


def generate_code_skeleton(method_spec: Dict, model_kwargs: Dict = None) -> str:
    """Return Python code (string) generated from the method_spec.

    This is intentionally a skeleton — user must fill in the real logic.
    """
    system_prompt, user_prompt = prompts.build_spec_to_code_prompt(method_spec)
    code = llm_client.call_llm(system_prompt, user_prompt, model_kwargs)
    return code


def save_generated_code(code: str, filename: str = "generated_strategy.py") -> str:
    """Save generated code under `generated/` and return the path."""
    out_dir = os.path.join(os.getcwd(), "generated")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(code)
    return path
