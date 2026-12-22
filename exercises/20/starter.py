# Exercise 20: a real Gemini request, checked and logged (review of lessons 17 to 20)
# Replace each "raise NotImplementedError". Run: python check.py   (it starts the practice server by itself)
import json
import re
import sqlite3
import time

import httpx


def build_request(prompt, system=None, temperature=0.7, max_tokens=None, schema=None):
    """Return a generateContent body: "contents" with one user message, "systemInstruction" if system is given, and
    "generationConfig" with "temperature", plus "maxOutputTokens" if max_tokens is given, plus
    "responseMimeType": "application/json" and "responseSchema" if schema is given."""
    raise NotImplementedError


def read_reply(data):
    """Return (text, total tokens) from a generateContent answer. If it has no "candidates" (a blocked prompt),
    raise ValueError("no answer")."""
    raise NotImplementedError


def parse_label(text, allowed):
    """The reply should be JSON like {"label": "billing", "confidence": 0.9}, maybe inside a ```json fence.
    Find the {...} with a regex (re.DOTALL), json.loads it, and return the dict. Raise ValueError if the label is
    not in allowed."""
    raise NotImplementedError


def generate_with_retry(client, model, body, tries=4, wait=0.05):
    """POST body to f"/models/{model}:generateContent" with client. On a 429, sleep wait * 2 ** attempt seconds
    (attempt = 0, 1, 2 ...) and try again, at most `tries` times. Otherwise call raise_for_status and return the JSON.
    If every try is a 429, call raise_for_status on the last answer."""
    raise NotImplementedError


def log_call(conn, model, tokens):
    """Create the table calls (model TEXT, tokens INTEGER) if it does not exist, and insert one row with ?
    placeholders, committed."""
    raise NotImplementedError


def tokens_by_model(conn):
    """{model: total tokens} with SUM and GROUP BY."""
    raise NotImplementedError
