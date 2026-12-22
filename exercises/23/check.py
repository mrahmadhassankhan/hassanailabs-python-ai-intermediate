# Checks exercise 23. Run: python check.py   (checks starter.py; starts the practice server by itself)
import os, sys, time
import httpx
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()
client = httpx.Client(base_url=URL + "/v1beta", headers={"x-goog-api-key": "k"}, timeout=30)


@c.test("parse_sse yields the JSON of each data: line only")
def _():
    lines = ['data: {"n": 1}', "", ": a comment", 'data: {"n": 2}', ""]
    same(list(c.load().parse_sse(lines)), [{"n": 1}, {"n": 2}], "list(parse_sse(lines))")


@c.test("chunk_text joins the text parts, and is empty when there is no text")
def _():
    m = c.load()
    same(m.chunk_text({"candidates": [{"content": {"parts": [{"text": "Hel"}, {"text": "lo"}]}}]}), "Hello", "two parts")
    same(m.chunk_text({"candidates": [{"content": {"parts": [{"functionCall": {"name": "clock"}}]}}]}), "", "a function call")
    same(m.chunk_text({"usageMetadata": {}}), "", "a chunk with no candidates")


@c.test("stream_text streams the real reply from the practice server in pieces")
def _():
    pieces = list(c.load().stream_text(client, "What is streaming?"))
    if len(pieces) < 3:
        raise AssertionError(f"expected the reply in several pieces, but got {len(pieces)}: {pieces!r}")
    same("".join(pieces), "(practice answer) You asked: What is streaming?", "the pieces joined")


@c.test("show writes each piece as it comes and returns the whole text")
def _():
    seen = []
    same(c.load().show(iter(["Hel", "lo", "!"]), seen.append), "Hello!", "show(...)")
    same(seen, ["Hel", "lo", "!"], "the pieces passed to write")


@c.test("time_to_first measures the wait for the first piece")
def _():
    def slow_start():
        time.sleep(0.2)
        yield "a"
        time.sleep(0.2)
        yield "b"
    first, text = c.load().time_to_first(slow_start())
    same(text, "ab", "the whole text")
    if not 0.15 <= first < 0.35:
        raise AssertionError(f"expected about 0.2 s to the first piece, but got {first!r}")


c.done()
