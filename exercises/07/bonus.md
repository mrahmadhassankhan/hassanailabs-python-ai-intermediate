# Bonus exercise 7: a cache decorator with a counter

Write a decorator `cache_replies(fn)` for a function `ask(prompt)` that calls a model. It keeps a dict inside the
closure: the first time a prompt is seen it calls `fn` and stores the reply, later it returns the stored reply. Give the
wrapper two extra attributes, `wrapper.hits` and `wrapper.misses`, that count both cases (functions are objects, so they
can have attributes).

Stack it with `@log_calls` from the exercise and decide which order logs only the real model calls. Lesson 10 shows the
standard library's version, `functools.lru_cache`. A solution is in `bonus-solution.py`.
