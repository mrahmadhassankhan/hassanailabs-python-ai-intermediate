# Checks exercise 21. Run: python check.py   (checks starter.py)
import asyncio, inspect, os, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("ask is a coroutine function that waits and answers")
def _():
    m = c.load()
    same(inspect.iscoroutinefunction(m.ask), True, "ask is defined with async def")
    same(asyncio.run(m.ask("hi", 0.01)), "answer: hi", 'asyncio.run(ask("hi", 0.01))')


@c.test("ask_all runs the calls at the same time, in order")
def _():
    m = c.load()
    start = time.perf_counter()
    got = asyncio.run(m.ask_all(["a", "b", "c"], 0.2))
    took = time.perf_counter() - start
    same(got, ["answer: a", "answer: b", "answer: c"], "the answers")
    if took > 0.45:
        raise AssertionError(f"3 calls of 0.2 s took {took:.2f} s: they ran one after another, use asyncio.gather")


@c.test("words is an async generator, and collect uses async for")
def _():
    m = c.load()
    same(inspect.isasyncgenfunction(m.words), True, "words is an async generator (async def with yield)")
    same(asyncio.run(m.collect("streams  arrive in   pieces")), "streams arrive in pieces", "collect(...)")


@c.test("read_all reads files in threads, in order")
def _():
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i, text in enumerate(["first", "سلام", "third"]):
            p = Path(tmp) / f"{i}.txt"
            p.write_text(text, encoding="utf-8")
            paths.append(p)
        same(asyncio.run(c.load().read_all(paths)), ["first", "سلام", "third"], "read_all(paths)")


@c.test("Timer measures an async with block")
def _():
    m = c.load()

    async def run():
        async with m.Timer() as t:
            await asyncio.sleep(0.1)
        return t.seconds

    took = asyncio.run(run())
    if not 0.09 <= took < 0.3:
        raise AssertionError(f"expected t.seconds to be about 0.1, but got {took!r}")


c.done()
