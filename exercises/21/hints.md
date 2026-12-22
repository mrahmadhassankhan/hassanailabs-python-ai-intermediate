# Exercise 21 hints

1. `ask`: `await asyncio.sleep(delay)` then `return "answer: " + prompt`. `ask_all`:
   `return await asyncio.gather(*(ask(p, delay) for p in prompts))`; the star spreads the coroutines as arguments.
2. `words`: a normal `for` loop over `text.split()` with `await asyncio.sleep(delay)` and `yield word` inside; delete the
   `raise` and the stray `yield`. `collect`: `async for word in words(text): found.append(word)`.
3. `read_all`: `asyncio.to_thread(Path(p).read_text, encoding="utf-8")` gives one awaitable per file; gather them.
   `Timer.__aenter__` stores `self.start = time.perf_counter()` and returns `self`; `__aexit__` sets `self.seconds`.
