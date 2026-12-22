# Exercise 19: a Gemini client on httpx, tested against the practice server
# Replace each "raise NotImplementedError". Run: python check.py   (it starts the practice server by itself)
from string import Template

import httpx

PROMPT = Template("Answer for $audience in one sentence.\n\nQuestion: $question")


def make_client(base_url, key, timeout=10.0):
    """Return an httpx.Client whose base_url is base_url + "/v1beta", that sends the header x-goog-api-key: key on
    every request, and has this timeout."""
    raise NotImplementedError


def generate(client, prompt, model="practice", system=None):
    """POST to /models/<model>:generateContent with {"contents": [{"role": "user", "parts": [{"text": prompt}]}]},
    plus "systemInstruction": {"parts": [{"text": system}]} when system is given. Call raise_for_status(), then
    return the text of the first candidate."""
    raise NotImplementedError


def count_tokens(client, prompt, model="practice"):
    """POST to /models/<model>:countTokens with the same "contents", and return the "totalTokens" number."""
    raise NotImplementedError


def safe_generate(client, prompt):
    """Like generate, but never raises: return "error 429" (with the real status code) for an HTTPStatusError,
    "timeout" for an httpx.TimeoutException, and "no connection" for an httpx.ConnectError."""
    raise NotImplementedError


def build_prompt(question, audience="a beginner"):
    """Fill PROMPT with string.Template's substitute."""
    raise NotImplementedError
