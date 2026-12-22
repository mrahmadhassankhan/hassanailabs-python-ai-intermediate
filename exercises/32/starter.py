"""Exercise 32: defences for an AI program.  Fill in the five TODOs, then run: python check.py"""
import json
import re
import secrets
from pathlib import Path


def fence(text, limit=4000):
    # TODO 1: raise ValueError when text is longer than limit. Remove any <untrusted> or </untrusted> inside it,
    # then return "<untrusted>\n" + text + "\n</untrusted>".
    raise NotImplementedError


def allowed_action(call, allow):
    # TODO 2: call is a model's functionCall, like {"name": "search", "args": {"query": "refunds"}}. allow maps each
    # allowed name to its arguments and their types, like {"search": {"query": str}}. Return True only when the name
    # is allowed, the argument names are exactly the expected ones, and every value has the expected type.
    raise NotImplementedError


def parse_reply(text, labels):
    # TODO 3: the model should answer {"label": ..., "confidence": ...}. Read it with json.loads (never eval). Return
    # (label, confidence as a float). Raise ValueError when it is not JSON, the label is not in labels, or the
    # confidence is not a number from 0 to 1.
    raise NotImplementedError


def safe_path(base, name):
    # TODO 4: the resolved path of name inside base, or ValueError when it would be outside base.
    raise NotImplementedError


def new_token():
    # TODO 5: a random URL-safe token from the secrets module, 32 bytes.
    raise NotImplementedError


def token_ok(given, expected):
    # TODO 5 (cont.): compare the two tokens with secrets.compare_digest.
    raise NotImplementedError
