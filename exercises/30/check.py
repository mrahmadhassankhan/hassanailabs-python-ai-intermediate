# Checks exercise 30. Run: python check.py   (checks starter.py; starts the practice server by itself)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
os.environ["AI_BASE_URL"] = practice_server()
os.environ["GEMINI_API_KEY"] = "practice-key"


def client():
    from fastapi.testclient import TestClient
    return TestClient(c.load().app)


@c.test("SummariseIn checks the text and the number of sentences")
def _():
    from pydantic import ValidationError
    m = c.load()
    same(m.SummariseIn(text="Hi").sentences, 2, 'SummariseIn(text="Hi").sentences')
    for bad in [{"text": ""}, {"text": "Hi", "sentences": 9}, {"text": "x" * 5001}]:
        try:
            m.SummariseIn(**bad)
        except ValidationError:
            pass
        else:
            raise AssertionError(f"SummariseIn({str(bad)[:40]}...) should be refused")


@c.test("get_key gives the key, or a 500 when the server has none")
def _():
    from fastapi import HTTPException
    same(c.load().get_key(), "practice-key", "get_key()")
    os.environ["GEMINI_API_KEY"] = ""
    try:
        c.load().get_key()
    except HTTPException as e:
        same(e.status_code, 500, "the status of the HTTPException")
    else:
        raise AssertionError("get_key() with no key should raise HTTPException(500)")
    finally:
        os.environ["GEMINI_API_KEY"] = "practice-key"


@c.test("GET /health answers ok")
def _():
    r = client().get("/health")
    same((r.status_code, r.json()), (200, {"status": "ok"}), "(status, JSON) of GET /health")


@c.test("POST /summarise returns the summary and the tokens, and 422 for bad input")
def _():
    r = client().post("/summarise", json={"text": "Python is a language. It is popular. It runs AI.", "sentences": 1})
    same(r.status_code, 200, "the status")
    same(r.json()["summary"], "(practice summary) Python is a language.", "the summary")
    same(isinstance(r.json()["tokens"], int), True, "tokens is an int")
    same(client().post("/summarise", json={"text": ""}).status_code, 422, "the status for an empty text")


@c.test("a busy model gives 503 and a failing one gives 502")
def _():
    same(client().post("/summarise", json={"text": "Hi [practice:busy-2]"}).status_code, 503, "the status when the model answers 429")
    same(client().post("/summarise", json={"text": "Hi [practice:error-500]"}).status_code, 502, "the status when the model answers 500")


c.done()
