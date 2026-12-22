# Exercise 21: async and await with a pretend model (no network needed)
# A solution. Run: python check.py solution.py
import asyncio
import time
from pathlib import Path


async def ask(prompt, delay=0.2):
    """Wait without blocking, then answer."""
    await asyncio.sleep(delay)
    return "answer: " + prompt


async def ask_all(prompts, delay=0.2):
    """All at once; answers in the order of the prompts."""
    return await asyncio.gather(*(ask(p, delay) for p in prompts))


async def words(text, delay=0.01):
    """One word at a time, like a stream."""
    for word in text.split():
        await asyncio.sleep(delay)
        yield word


async def collect(text):
    """async for over the async generator."""
    found = []
    async for word in words(text):
        found.append(word)
    return " ".join(found)


async def read_all(paths):
    """Blocking reads in threads, all at once."""
    return await asyncio.gather(*(asyncio.to_thread(Path(p).read_text, encoding="utf-8") for p in paths))


class Timer:
    """async with Timer() as t: ...  then t.seconds"""

    async def __aenter__(self):
        self.start = time.perf_counter()
        return self

    async def __aexit__(self, *exc):
        self.seconds = time.perf_counter() - self.start
