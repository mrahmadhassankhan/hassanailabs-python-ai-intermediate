"""A small Gemini client. The tests in tests/ never touch the network."""
import os

import httpx

URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def get_key():
    key = os.environ.get("GEMINI_API_KEY", "")
    if not key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    return key


def ask(prompt, model="gemini-2.5-flash"):
    response = httpx.post(URL.format(model=model), headers={"x-goog-api-key": get_key()},
                          json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=30)
    response.raise_for_status()
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]


def cost(tokens, dollars_per_million=0.30):
    return tokens * dollars_per_million / 1_000_000


def show(reply):
    print(f"AI: {reply.strip()}")


def label(text):
    """Pick a support label by keywords.

    >>> label("My card was charged twice")
    'billing'
    >>> label("The app crashes on start")
    'bug'
    """
    words = text.lower()
    if "charged" in words or "refund" in words:
        return "billing"
    if "crash" in words or "error" in words:
        return "bug"
    return "other"
