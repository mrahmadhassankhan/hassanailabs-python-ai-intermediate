# Checks exercise 22. Run: python check.py   (checks starter.py; starts the practice server by itself)
import asyncio, os, sys, time
import httpx
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, practice_server, same

c = Check(__file__)
URL = practice_server()


def run(fn, *args):
    async def go():
        async with httpx.AsyncClient(base_url=URL + "/v1beta", headers={"x-goog-api-key": "k"}, timeout=10) as client:
            return await fn(client, *args)
    return asyncio.run(go())


@c.test("ask makes one async call and returns the text")
def _():
    same(run(c.load().ask, "What is asyncio?"), "(practice answer) You asked: What is asyncio?", "ask(client, ...)")


@c.test("ask_with_retry retries 429 and 500, but not other errors such as 401")
def _():
    m = c.load()
    same(run(m.ask_with_retry, "Busy one [practice:busy-2]"), "(practice answer) You asked: Busy one [practice:busy-2]",
         "the answer after two 429s")
    same(run(m.ask_with_retry, "Broken one [practice:error-500]"),
         "(practice answer) You asked: Broken one [practice:error-500]", "the answer after one 500")

    async def no_key(client, prompt):
        del client.headers["x-goog-api-key"]
        return await m.ask_with_retry(client, prompt)
    try:
        run(no_key, "x")
    except httpx.HTTPStatusError as e:
        same(e.response.status_code, 401, "the status of the error raised without a key")
    else:
        raise AssertionError("a 401 should be raised, not retried away")


@c.test("run_all keeps the order and never runs more than `limit` calls at once")
def _():
    m = c.load()
    prompts = [f"Question {i} [practice:slow-0.2]" for i in range(6)]
    start = time.perf_counter()
    got = run(m.run_all, prompts, 3)
    took = time.perf_counter() - start
    same([g.split("Question ")[1][0] for g in got], list("012345"), "the order of the answers")
    if took < 0.38:
        raise AssertionError(f"6 calls of 0.2 s with a limit of 3 took {took:.2f} s: more than 3 ran at once")
    if took > 1.0:
        raise AssertionError(f"6 calls of 0.2 s with a limit of 3 took {took:.2f} s: they did not run together")


@c.test("with_timeout returns the result, or None when it is too slow")
def _():
    m = c.load()
    fast, slow = asyncio.sleep(0.01, result="fast"), asyncio.sleep(2, result="slow")
    try:
        same(asyncio.run(m.with_timeout(fast, 0.5)), "fast", "with_timeout of a fast call")
        same(asyncio.run(m.with_timeout(slow, 0.1)), None, "with_timeout of a slow call")
    finally:
        fast.close()
        slow.close()


@c.test("answers_or_errors keeps going when one call fails")
def _():
    m = c.load()
    got = run(m.answers_or_errors, ["One", "Two [practice:busy-1]", "Three"])
    same(got, ["(practice answer) You asked: One", "error 429", "(practice answer) You asked: Three"],
         "answers_or_errors(...)")


c.done()
