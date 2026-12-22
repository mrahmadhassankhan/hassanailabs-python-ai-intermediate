# Exercise 22 explained

Sending a thousand prompts at once would hit the rate limit at once. A `Semaphore(limit)` is a gate with `limit` keys:
each call takes a key for its duration, so at most `limit` run together while `gather` still keeps the answers in order.

Retries are only for errors that may go away: 429 (busy) and 500 or 503 (server trouble). A 400 or 404 will fail the
same way every time, so it is raised at once. Waiting twice as long after each failure (exponential backoff) gives the
server room; the random jitter stops many clients from retrying at exactly the same moment.

`asyncio.timeout` cancels whatever is inside the block when time runs out and raises `TimeoutError`, so one stuck call
cannot hang your whole program. `gather(..., return_exceptions=True)` returns errors as values, so one bad prompt does
not throw away the other answers.

Another way for `run_all`: `asyncio.TaskGroup`, which cancels every call when one fails; choose it when partial results
are useless.
