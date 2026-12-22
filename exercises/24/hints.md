# Exercise 24 hints

1. `load_prompts`: `for number, line in enumerate(text.splitlines(), start=1):`, skip empty lines, `json.loads` the
   rest, and `raise ValueError(f"line {number}: ...")` when `"id"` or `"prompt"` is missing.
2. `run_one`: everything inside `async with gate:`. Start the clock, then a retry loop: `continue` after a short
   `await asyncio.sleep(...)` for 429, 500 or 503 (but not on the last try); otherwise `try: r.raise_for_status()` and read
   the text, `except httpx.HTTPStatusError as e: error = type(e).__name__`, then `break`.
3. `run_batch`: one `asyncio.Semaphore(concurrency)` shared by all, then `gather`. `summarise`: keep the results whose
   `"answer"` is not None and compute from them. `join_stream`: lesson 23's loop over `data: ` lines.
