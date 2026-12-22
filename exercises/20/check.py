# Checks exercise 20. Run: python check.py   (checks starter.py; starts the practice server by itself)
import os, sqlite3, sys
import httpx
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()
SCHEMA = {"type": "OBJECT", "properties": {"label": {"type": "STRING"}}, "required": ["label"]}


@c.test("build_request builds contents, systemInstruction and generationConfig")
def _():
    m = c.load()
    same(m.build_request("hi"), {"contents": [{"role": "user", "parts": [{"text": "hi"}]}],
                                 "generationConfig": {"temperature": 0.7}}, 'build_request("hi")')
    got = m.build_request("hi", system="Be brief", temperature=0.1, max_tokens=50, schema=SCHEMA)
    same(got["systemInstruction"], {"parts": [{"text": "Be brief"}]}, "systemInstruction")
    same(got["generationConfig"], {"temperature": 0.1, "maxOutputTokens": 50, "responseMimeType": "application/json",
                                   "responseSchema": SCHEMA}, "generationConfig with every option")


@c.test("read_reply returns the text and the total tokens, or raises ValueError")
def _():
    m = c.load()
    data = {"candidates": [{"content": {"parts": [{"text": "Hi!"}]}}], "usageMetadata": {"totalTokenCount": 9}}
    same(m.read_reply(data), ("Hi!", 9), "read_reply of a normal answer")
    try:
        m.read_reply({"promptFeedback": {"blockReason": "SAFETY"}})
    except ValueError:
        pass
    else:
        raise AssertionError("read_reply of a blocked answer should raise ValueError")


@c.test("parse_label reads JSON, also inside a fence, and checks the label")
def _():
    m = c.load()
    allowed = {"billing", "shipping"}
    same(m.parse_label('```json\n{"label": "billing", "confidence": 0.9}\n```', allowed),
         {"label": "billing", "confidence": 0.9}, "parse_label of a fenced reply")
    try:
        m.parse_label('{"label": "poetry"}', allowed)
    except ValueError:
        pass
    else:
        raise AssertionError("a label that is not allowed should raise ValueError")


@c.test("generate_with_retry waits on 429 and then returns the answer from the practice server")
def _():
    m = c.load()
    client = httpx.Client(base_url=URL + "/v1beta", headers={"x-goog-api-key": "k"}, timeout=10)
    body = m.build_request("Labels: billing, shipping\nMessage: my parcel is late [practice:busy-2]", schema=SCHEMA)
    data = m.generate_with_retry(client, "practice", body)
    same(m.parse_label(m.read_reply(data)[0], {"billing", "shipping"})["label"], "shipping", "the label after two 429s")


@c.test("log_call and tokens_by_model add up tokens per model in SQLite")
def _():
    m = c.load()
    conn = sqlite3.connect(":memory:")
    for model, tokens in [("flash", 100), ("pro", 300), ("flash", 50)]:
        m.log_call(conn, model, tokens)
    same(conn.in_transaction, False, "conn.in_transaction after log_call (commit it)")
    same(m.tokens_by_model(conn), {"flash": 150, "pro": 300}, "tokens_by_model(conn)")


c.done()
