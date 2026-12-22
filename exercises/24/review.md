# Review: lessons 21 to 24

Answer each question first, then read the answer.

1. What do you get when you call an `async def` function without `await`?
   **Answer:** a coroutine object; nothing runs, and Python warns that it was never awaited.
2. Why must async code use `asyncio.sleep` and never `time.sleep`?
   **Answer:** `time.sleep` blocks the whole event loop, so no other task can run while it waits.
3. What does a shared `asyncio.Semaphore(4)` do in a batch of 100 calls?
   **Answer:** it lets at most 4 calls run at the same time; the others wait at the gate.
4. Which HTTP errors are worth retrying, and how?
   **Answer:** 429 and 500 or 503, with exponential backoff and jitter; a 400 or 401 fails the same way every time.
5. What does streaming improve, and what does it not change?
   **Answer:** the time to the first token; the total time of the answer stays about the same.
