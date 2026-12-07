"""Optional Grok API helper for explanations and commentary."""

import os
from typing import Optional

try:
    import requests
except ImportError:
    requests = None


def explain_with_grok(prompt: str, model: str = "grok-4") -> str:
    """
    Call Grok for an explanation. Returns a message if no key or library is available.
    """
    if requests is None:
        return "requests library not installed — cannot call Grok API."

    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        return "No XAI_API_KEY environment variable set. Skipping AI commentary."

    try:
        response = requests.post(
            "https://api.x.ai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a helpful chemical engineering assistant. Explain calculations clearly for a graduate engineer. Highlight assumptions, typical ranges, and any safety considerations. Be concise.",
                    },
                    {"role": "user", "content": prompt},
                ],
                "max_tokens": 400,
                "temperature": 0.3,
            },
            timeout=30,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        return f"Grok API call failed: {e}"
