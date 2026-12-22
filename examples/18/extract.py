import json
import re

FENCE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)   # a ```json ... ``` block, lazily
BRACES = re.compile(r"\{.*\}", re.DOTALL)                          # else: from the first { to the last }


def extract_json(reply):
    """Models often wrap JSON in text and code fences. Find it, then parse it."""
    m = FENCE.search(reply) or BRACES.search(reply)
    if not m:
        raise ValueError("no JSON in the reply")
    return json.loads(m.group(1) if m.re is FENCE else m.group(0))


replies = [
    'Sure! Here is the result:\n```json\n{"label": "billing", "confidence": 0.92}\n```\nAnything else?',
    'The answer is {"label": "bug", "confidence": 0.7} as requested.',
    '{"label": "shipping", "confidence": 0.55}',
]
for reply in replies:
    print(extract_json(reply))
