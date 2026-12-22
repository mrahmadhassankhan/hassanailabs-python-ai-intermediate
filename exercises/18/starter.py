# Exercise 18: regular expressions for model replies and logs
# Replace each "raise NotImplementedError". Run: python check.py
import json
import re


def extract_json(reply):
    """Return the parsed JSON object inside a model reply. Look for a ```json ... ``` block first (re.DOTALL and a
    lazy .*?); if there is none, take everything from the first { to the last }. Raise ValueError if there is no JSON."""
    raise NotImplementedError


def parse_usage(line):
    """From "model=gemini-2.5-flash tokens=812 ms=930" return {"model": "gemini-2.5-flash", "tokens": 812, "ms": 930}.
    Use named groups (?P<model>...) and so on. The three parts may be in ANY order. Return None if one is missing."""
    raise NotImplementedError


def redact(text):
    """Hide secrets before logging: every API key (AIza followed by 10 or more letters, digits, _ or -) becomes "[key]",
    and every email such as ali.khan@example.com becomes "a***@example.com" (keep the first letter and the domain).
    Use re.sub, with a function for the emails."""
    raise NotImplementedError


def sentences(text):
    """Split text into sentences after . ! or ? followed by spaces. Use a lookbehind (?<=[.!?]) in re.split, so the
    punctuation stays with its sentence. Drop empty strings."""
    raise NotImplementedError


def dollar_costs(text):
    """Every amount written after a $ sign, as floats: "flash $0.30, pro $1.25, 5 USD" gives [0.3, 1.25].
    Use a lookbehind for the $."""
    raise NotImplementedError
