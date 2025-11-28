"""Light wrapper around Google's Gemini API.

All calls to LLMs should go through this module so providers can be swapped later.
"""
from typing import Optional
import os
import json
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# Ensure current dir is in path for imports
if __name__ != '__main__' and os.path.dirname(__file__) not in sys.path:
    sys.path.insert(0, os.path.dirname(__file__))

import config

load_dotenv()

_GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not _GEMINI_API_KEY:
    # We don't raise here so importing the module in dev doesn't crash; calls will fail later with clearer messages.
    pass
else:
    genai.configure(api_key=_GEMINI_API_KEY)


def _extract_message_content(response) -> str:
    """Extract text content from Gemini response."""
    try:
        # Gemini response shape: response.text
        if hasattr(response, 'text'):
            return response.text
        # Fallback for parts
        if hasattr(response, 'parts') and response.parts:
            return response.parts[0].text if hasattr(response.parts[0], 'text') else str(response.parts[0])
    except Exception:
        pass
    
    # Last resort
    return str(response)


def call_llm(system_prompt: str, user_prompt: str, model_kwargs: Optional[dict] = None) -> str:
    """Call the Gemini chat model and return assistant content as string.

    Parameters:
    - system_prompt: system role prompt
    - user_prompt: user prompt
    - model_kwargs: optional overrides for model/temperature/max_tokens
    """
    if model_kwargs is None:
        model_kwargs = config.get_default_model_config()

    try:
        model_name = model_kwargs.get("model")
        # Ensure model name is in correct format for Gemini
        if not model_name.startswith("models/"):
            model_name = f"models/{model_name}"
        
        # Initialize the Gemini model
        model = genai.GenerativeModel(
            model_name=model_name,
            generation_config=genai.types.GenerationConfig(
                temperature=model_kwargs.get("temperature"),
                max_output_tokens=model_kwargs.get("max_tokens"),
            ),
        )
        
        # Combine system and user prompts
        combined_prompt = f"{system_prompt}\n\n{user_prompt}"
        
        # Generate response
        response = model.generate_content(combined_prompt)
        content = _extract_message_content(response)
        return content
    except Exception as exc:  # pragma: no cover - runtime network/SDK errors
        print("Error calling Gemini LLM:", exc)
        raise
