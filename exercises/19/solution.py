# Exercise 19: a Gemini client on httpx, tested against the practice server
# A solution. Run: python check.py solution.py
from string import Template

import httpx

PROMPT = Template("Answer for $audience in one sentence.\n\nQuestion: $question")


def make_client(base_url, key, timeout=10.0):
    """One client, reused: base URL, key header and timeout set once."""
    return httpx.Client(base_url=base_url + "/v1beta", headers={"x-goog-api-key": key}, timeout=timeout)


def generate(client, prompt, model="practice", system=None):
    """One generateContent call."""
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    r = client.post(f"/models/{model}:generateContent", json=body)
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


def count_tokens(client, prompt, model="practice"):
    """How many tokens the prompt is, before you pay for it."""
    r = client.post(f"/models/{model}:countTokens", json={"contents": [{"parts": [{"text": prompt}]}]})
    r.raise_for_status()
    return r.json()["totalTokens"]


def safe_generate(client, prompt):
    """Errors become short strings."""
    try:
        return generate(client, prompt)
    except httpx.HTTPStatusError as e:
        return f"error {e.response.status_code}"
    except httpx.TimeoutException:
        return "timeout"
    except httpx.ConnectError:
        return "no connection"


def build_prompt(question, audience="a beginner"):
    """The prompt from the template."""
    return PROMPT.substitute(audience=audience, question=question)
