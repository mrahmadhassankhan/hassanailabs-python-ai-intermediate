# Exercise 18: regular expressions for model replies and logs
# A solution. Run: python check.py solution.py
import json
import re

FENCE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.DOTALL)
BRACES = re.compile(r"\{.*\}", re.DOTALL)
FIELDS = {name: re.compile(rf"\b{name}=(?P<{name}>[\w.-]+)") for name in ("model", "tokens", "ms")}
KEY = re.compile(r"AIza[\w-]{10,}")
EMAIL = re.compile(r"\b([\w.+-])[\w.+-]*@([\w-]+(?:\.[\w-]+)+)")


def extract_json(reply):
    """A fenced block first, then the outermost braces."""
    m = FENCE.search(reply)
    text = m.group(1) if m else None
    if text is None:
        m = BRACES.search(reply)
        if not m:
            raise ValueError("no JSON in the reply")
        text = m.group(0)
    return json.loads(text)


def parse_usage(line):
    """Each field by its own named group, so the order does not matter."""
    found = {}
    for name, pattern in FIELDS.items():
        m = pattern.search(line)
        if not m:
            return None
        found[name] = m.group(name)
    return {"model": found["model"], "tokens": int(found["tokens"]), "ms": int(found["ms"])}


def redact(text):
    """Keys become [key]; emails keep the first letter and the domain."""
    text = KEY.sub("[key]", text)
    return EMAIL.sub(lambda m: f"{m.group(1)}***@{m.group(2)}", text)


def sentences(text):
    """Split after . ! ? and keep the punctuation."""
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def dollar_costs(text):
    """Amounts after a $ sign."""
    return [float(x) for x in re.findall(r"(?<=\$)\d+(?:\.\d+)?", text)]
