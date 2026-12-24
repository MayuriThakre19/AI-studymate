"""Loads settings from the .env file so secrets never live in the code."""

import os

from dotenv import load_dotenv

load_dotenv()


def get_api_key() -> str | None:
    """Return the LLM API key from .env, or None if it is not set."""
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key or key == "your_api_key_here":
        return None
    return key
