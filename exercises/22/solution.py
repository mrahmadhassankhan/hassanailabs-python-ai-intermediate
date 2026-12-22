# Exercise 22: many model calls at once, with a limit, retries and timeouts
# A solution. Run: python check.py solution.py
import asyncio
import random

import httpx


async def ask(client, prompt):
    """One call."""
    r = await client.post("/models/practice:generateContent", json={"contents": [{"parts": [{"text": prompt}]}]})
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


async def ask_with_retry(client, prompt, tries=4, base=0.02):
    """Exponential backoff with jitter, for busy and server errors only."""
    for attempt in range(tries):
        try:
            return await ask(client, prompt)
        except httpx.HTTPStatusError as e:
            if e.response.status_code not in (429, 500, 503) or attempt == tries - 1:
                raise
            delay = base * 2 ** attempt
            await asyncio.sleep(delay + random.uniform(0, delay))


async def run_all(client, prompts, limit):
    """At most `limit` calls at once, answers in order."""
    gate = asyncio.Semaphore(limit)

    async def one(prompt):
        async with gate:
            return await ask_with_retry(client, prompt)

    return await asyncio.gather(*(one(p) for p in prompts))


async def with_timeout(coro, seconds):
    """The result, or None if it takes too long."""
    try:
        async with asyncio.timeout(seconds):
            return await coro
    except TimeoutError:
        return None


async def answers_or_errors(client, prompts):
    """Errors become strings instead of stopping everything."""
    results = await asyncio.gather(*(ask(client, p) for p in prompts), return_exceptions=True)
    return [f"error {r.response.status_code}" if isinstance(r, httpx.HTTPStatusError) else r for r in results]
