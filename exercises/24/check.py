# Checks exercise 24. Run: python check.py   (checks starter.py; starts the practice server by itself)
import asyncio, os, sys, time
import httpx
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()


def batch(items, concurrency, key="k"):
    async def go():
        async with httpx.AsyncClient(base_url=URL + "/v1beta", headers={"x-goog-api-key": key}, timeout=10) as client:
            return await c.load().run_batch(client, items, concurrency)
    return asyncio.run(go())


@c.test("load_prompts reads JSON Lines and reports a bad line by its number")
def _():
    m = c.load()
    same(m.load_prompts('{"id": "a", "prompt": "hi"}\n\n{"id": "b", "prompt": "yo"}\n'),
         [{"id": "a", "prompt": "hi"}, {"id": "b", "prompt": "yo"}], "load_prompts of two rows and an empty line")
    try:
        m.load_prompts('{"id": "a", "prompt": "hi"}\n{"id": "b"}\n')
    except ValueError as e:
        same("line 2" in str(e), True, f"'line 2' in the message {str(e)!r}")
    else:
        raise AssertionError("a row with no prompt should raise ValueError")


@c.test("run_batch answers every prompt in order, retrying 429 and 500")
def _():
    items = [{"id": "1", "prompt": "What is A?"}, {"id": "2", "prompt": "What is B? [practice:busy-1]"},
             {"id": "3", "prompt": "What is C? [practice:error-500]"}]
    got = batch(items, 2)
    same([r["id"] for r in got], ["1", "2", "3"], "the ids, in order")
    same([r["answer"] for r in got], ["(practice answer) You asked: " + i["prompt"] for i in items], "the answers")
    same(all(isinstance(r["ms"], int) and r["error"] is None for r in got), True, "every ms is an int and every error None")


@c.test("run_batch keeps the concurrency limit")
def _():
    items = [{"id": str(i), "prompt": f"Q{i} [practice:slow-0.2]"} for i in range(4)]
    start = time.perf_counter()
    batch(items, 2)
    took = time.perf_counter() - start
    if not 0.38 <= took < 0.9:
        raise AssertionError(f"4 calls of 0.2 s, 2 at a time, should take about 0.4 s, but took {took:.2f} s")


@c.test("a failed call gives answer None and an error name, and summarise counts it")
def _():
    m = c.load()
    got = batch([{"id": "x", "prompt": "hi"}], 1, key="")
    same((got[0]["answer"], got[0]["error"]), (None, "HTTPStatusError"), "(answer, error) with no key")
    results = [{"answer": "a", "ms": 100}, {"answer": None, "ms": 5}, {"answer": "b", "ms": 301}]
    same(m.summarise(results), {"prompts": 3, "answered": 2, "failed": 1, "mean_ms": 200}, "summarise(...)")
    same(m.summarise([]), {"prompts": 0, "answered": 0, "failed": 0, "mean_ms": 0}, "summarise([])")


@c.test("join_stream joins a streamed reply")
def _():
    lines = ['data: {"candidates": [{"content": {"parts": [{"text": "Hel"}]}}]}', "",
             'data: {"candidates": [{"content": {"parts": [{"text": "lo!"}]}}]}', ""]
    same(c.load().join_stream(lines), "Hello!", "join_stream(lines)")


c.done()
