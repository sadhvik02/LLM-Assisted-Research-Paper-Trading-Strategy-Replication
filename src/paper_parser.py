"""Parse paper text into a structured method specification using the LLM."""
from typing import Any, Dict
import json
import re
import sys
import os

# Ensure current dir is in path for imports
if __name__ != '__main__' and os.path.dirname(__file__) not in sys.path:
    sys.path.insert(0, os.path.dirname(__file__))

import llm_client
import prompts


def extract_method_spec(paper_text: str) -> Dict[str, Any]:
    """Call the LLM to extract a method specification dict from paper text.

    Returns a dict with keys like task_type, input_data, target, model_type, universe, horizon,
    main_features, trading_logic, evaluation_metrics.
    """
    system_prompt, user_prompt = prompts.build_paper_to_spec_prompt(paper_text)
    raw = llm_client.call_llm(system_prompt, user_prompt)

    # Try to parse JSON directly
    try:
        parsed = json.loads(raw.strip())
        return parsed
    except Exception:
        pass
    
    # Try to find and extract JSON substring
    # Look for content between first { and last }
    start_idx = raw.find('{')
    end_idx = raw.rfind('}')
    
    if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
        json_text = raw[start_idx:end_idx + 1]
        try:
            parsed = json.loads(json_text)
            return parsed
        except Exception:
            pass

    # As a last resort, raise an informative error
    raise ValueError(
        "Failed to parse JSON method spec from LLM output. Raw output:\n" + raw[:1000]
    )
