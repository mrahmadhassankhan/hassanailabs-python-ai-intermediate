# Exercise 22 hints

1. `ask` is lesson 19's `generate` with `await` before `client.post`. In `ask_with_retry`, loop over
   `range(tries)`: `try: return await ask(client, prompt)` and in `except httpx.HTTPStatusError as e:` re-raise
   (a bare `raise`) when the status is not 429, 500 or 503, or when it is the last attempt.
2. `run_all`: make `gate = asyncio.Semaphore(limit)` and a small inner `async def one(prompt)` that does
   `async with gate: return await ask_with_retry(client, prompt)`. Then gather `one(p)` for every prompt.
3. `with_timeout`: `try:` / `async with asyncio.timeout(seconds): return await coro` / `except TimeoutError: return None`.
   `answers_or_errors`: gather with `return_exceptions=True`, then turn each `httpx.HTTPStatusError` into
   `f"error {r.response.status_code}"` with a list comprehension.
