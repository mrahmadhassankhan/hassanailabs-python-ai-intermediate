# Checks exercise 18. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("extract_json finds JSON in a fenced block, in plain text, or raises ValueError")
def _():
    m = c.load()
    same(m.extract_json('Sure!\n```json\n{"label": "bug",\n "tags": ["ui"]}\n```\nAnything else? {"no": 1}'),
         {"label": "bug", "tags": ["ui"]}, "extract_json of a reply with a ```json block")
    same(m.extract_json('The answer is {"label": "billing"} as asked.'), {"label": "billing"}, "extract_json of plain text")
    try:
        m.extract_json("I am not sure.")
    except ValueError:
        pass
    else:
        raise AssertionError("extract_json('I am not sure.') should raise ValueError")


@c.test("parse_usage reads named fields in any order")
def _():
    m = c.load()
    same(m.parse_usage("2026-12-21 model=gemini-2.5-flash tokens=812 ms=930"),
         {"model": "gemini-2.5-flash", "tokens": 812, "ms": 930}, "parse_usage of a log line")
    same(m.parse_usage("ms=12 model=practice tokens=5"), {"model": "practice", "tokens": 5, "ms": 12}, "another order")
    same(m.parse_usage("model=practice ms=12"), None, "parse_usage with tokens missing")


@c.test("redact hides API keys and emails")
def _():
    m = c.load()
    same(m.redact("key=AIzaSyD-abc_123XYZ sent to ali.khan@example.com.pk"), "key=[key] sent to a***@example.com.pk",
         "redact of a log line")
    same(m.redact("AIza short"), "AIza short", "redact of 'AIza short' (too short to be a key)")


@c.test("sentences splits after . ! ? and keeps the punctuation")
def _():
    same(c.load().sentences("Hi there! How are you?  I am fine. Thanks"),
         ["Hi there!", "How are you?", "I am fine.", "Thanks"], "sentences(...)")


@c.test("dollar_costs finds amounts after a $ sign only")
def _():
    same(c.load().dollar_costs("flash $0.30, pro $1.25, lite $2 and 5 USD"), [0.3, 1.25, 2.0], "dollar_costs(...)")


c.done()
