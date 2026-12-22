# Exercise 20: a real Gemini request, checked and logged (review of lessons 17 to 20)
# A solution. Run: python check.py solution.py
import json
import re
import sqlite3
import time

import httpx


def build_request(prompt, system=None, temperature=0.7, max_tokens=None, schema=None):
    """A generateContent body."""
    config = {"temperature": temperature}
    if max_tokens:
        config["maxOutputTokens"] = max_tokens
    if schema:
        config["responseMimeType"] = "application/json"
        config["responseSchema"] = schema
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": config}
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    return body


def read_reply(data):
    """(text, total tokens)"""
    if not data.get("candidates"):
        raise ValueError("no answer")
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    return text, data.get("usageMetadata", {}).get("totalTokenCount", 0)


def parse_label(text, allowed):
    """JSON from the reply, with a known label."""
    m = re.search(r"\{.*\}", text, re.DOTALL)
    if not m:
        raise ValueError("no JSON in the reply")
    result = json.loads(m.group(0))
    if result.get("label") not in allowed:
        raise ValueError(f"unknown label {result.get('label')!r}")
    return result


def generate_with_retry(client, model, body, tries=4, wait=0.05):
    """Wait longer after each 429."""
    for attempt in range(tries):
        r = client.post(f"/models/{model}:generateContent", json=body)
        if r.status_code != 429:
            break
        time.sleep(wait * 2 ** attempt)
    r.raise_for_status()
    return r.json()


def log_call(conn, model, tokens):
    """One row per call."""
    with conn:
        conn.execute("CREATE TABLE IF NOT EXISTS calls (model TEXT, tokens INTEGER)")
        conn.execute("INSERT INTO calls (model, tokens) VALUES (?, ?)", (model, tokens))


def tokens_by_model(conn):
    """{model: total tokens}"""
    return dict(conn.execute("SELECT model, SUM(tokens) FROM calls GROUP BY model").fetchall())
