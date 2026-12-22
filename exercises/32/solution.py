"""Exercise 32 (solution): defences for an AI program."""
import json
import re
import secrets
from pathlib import Path


def fence(text, limit=4000):
    if len(text) > limit:
        raise ValueError(f"the text has {len(text)} characters; the limit is {limit}")
    clean = re.sub(r"</?untrusted>", "", text)
    return f"<untrusted>\n{clean}\n</untrusted>"


def allowed_action(call, allow):
    name, args = call.get("name"), call.get("args", {})
    if name not in allow:
        return False
    expected = allow[name]
    return set(args) == set(expected) and all(isinstance(args[k], expected[k]) for k in args)


def parse_reply(text, labels):
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"not JSON: {e}") from None
    if not isinstance(data, dict) or data.get("label") not in labels:
        raise ValueError(f"unexpected label in {text!r}")
    confidence = data.get("confidence")
    if not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
        raise ValueError(f"bad confidence in {text!r}")
    return data["label"], float(confidence)


def safe_path(base, name):
    base = Path(base).resolve()
    path = (base / name).resolve()
    if not path.is_relative_to(base):
        raise ValueError(f"{name!r} is outside {base.name}")
    return path


def new_token():
    return secrets.token_urlsafe(32)


def token_ok(given, expected):
    return secrets.compare_digest(given.encode(), expected.encode())
