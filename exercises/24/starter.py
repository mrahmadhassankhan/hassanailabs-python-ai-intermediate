# Exercise 24: the heart of a batch prompt runner (review of lessons 21 to 24)
# Replace each "raise NotImplementedError". Run: python check.py   (it starts the practice server by itself)
import asyncio
import json
import time

import httpx


def load_prompts(text):
    """Parse JSON Lines text into a list of dicts, skipping empty lines. If a row has no "id" or no "prompt",
    raise ValueError with a message that contains "line N" (N = the line number, counting from 1)."""
    raise NotImplementedError


async def run_one(client, gate, item, tries=3):
    """Inside "async with gate", POST {"contents": [{"parts": [{"text": item["prompt"]}]}]} to
    "/models/practice:generateContent". Retry a 429, 500 or 503 (sleep 0.01 * 2 ** attempt) up to `tries` times.
    Return {"id": ..., "answer": text or None, "error": None or "HTTPStatusError", "ms": whole milliseconds}."""
    raise NotImplementedError


async def run_batch(client, items, concurrency):
    """Run every item with run_one, at most `concurrency` at once (one shared asyncio.Semaphore), and return the
    results in the order of the items."""
    raise NotImplementedError


def summarise(results):
    """{"prompts": how many, "answered": how many have an answer, "failed": how many do not,
    "mean_ms": the mean "ms" of the answered ones, rounded to a whole number (0 if none)}."""
    raise NotImplementedError


def join_stream(lines):
    """Review of lesson 23: from server-sent event lines ("data: {json}" and empty lines) of a streamed reply,
    return the whole text, joined from the first part of each chunk."""
    raise NotImplementedError
