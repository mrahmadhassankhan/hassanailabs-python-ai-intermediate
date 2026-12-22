# Exercise 22: many model calls at once, with a limit, retries and timeouts
# Replace each "raise NotImplementedError". Run: python check.py   (it starts the practice server by itself)
import asyncio
import random

import httpx


async def ask(client, prompt):
    """POST {"contents": [{"parts": [{"text": prompt}]}]} to "/models/practice:generateContent" with the async client,
    call raise_for_status(), and return the text of the first candidate."""
    raise NotImplementedError


async def ask_with_retry(client, prompt, tries=4, base=0.02):
    """Call ask. If it raises httpx.HTTPStatusError with status 429, 500 or 503, sleep base * 2 ** attempt plus a
    random jitter between 0 and that delay, and try again. Any other status: raise at once. After `tries` failed
    attempts, raise the last error."""
    raise NotImplementedError


async def run_all(client, prompts, limit):
    """Ask every prompt with ask_with_retry, with at most `limit` calls running at the same time
    (asyncio.Semaphore). Return the answers in the order of the prompts."""
    raise NotImplementedError


async def with_timeout(coro, seconds):
    """Await coro inside "async with asyncio.timeout(seconds)". Return its result, or None on TimeoutError."""
    raise NotImplementedError


async def answers_or_errors(client, prompts):
    """Ask every prompt with ask (no retries), all at once, with gather(..., return_exceptions=True). Return a list
    with the text for each success and the string "error <status code>" for each httpx.HTTPStatusError."""
    raise NotImplementedError
