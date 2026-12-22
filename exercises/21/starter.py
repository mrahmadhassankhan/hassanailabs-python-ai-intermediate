# Exercise 21: async and await with a pretend model (no network needed)
# Replace each "raise NotImplementedError". Run: python check.py
import asyncio
import time
from pathlib import Path


async def ask(prompt, delay=0.2):
    """Pretend model: wait `delay` seconds WITHOUT blocking (asyncio.sleep), then return "answer: " + prompt."""
    raise NotImplementedError


async def ask_all(prompts, delay=0.2):
    """Ask every prompt AT THE SAME TIME with asyncio.gather, and return the answers in the same order.
    Three prompts must take about `delay` seconds in total, not three times as long."""
    raise NotImplementedError


async def words(text, delay=0.01):
    """An async generator: for each word of text, await asyncio.sleep(delay), then yield the word."""
    raise NotImplementedError
    yield


async def collect(text):
    """Use "async for" over words(text) to build the list of words, and return " ".join of it."""
    raise NotImplementedError


async def read_all(paths):
    """Read every file with Path(p).read_text(encoding="utf-8") inside asyncio.to_thread, all at once with gather,
    and return the texts in order."""
    raise NotImplementedError


class Timer:
    """An async context manager. "async with Timer() as t:" sets t.seconds to the time the block took
    (use time.perf_counter in __aenter__ and __aexit__)."""

    async def __aenter__(self):
        raise NotImplementedError

    async def __aexit__(self, *exc):
        raise NotImplementedError
