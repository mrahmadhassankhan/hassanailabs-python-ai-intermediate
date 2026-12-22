# Exercise 7 hints

1. `make_counter`: set `count = 0`, define `counter()` inside with `nonlocal count`, add 1 and return it, and finally
   `return counter` (no brackets: you return the function, not a call).
2. A decorator defines `wrapper(*args, **kwargs)` inside, puts `@wraps(fn)` on it, does its extra work, calls
   `fn(*args, **kwargs)` and returns the result; then the decorator returns `wrapper`. `retry(times)` adds one more level:
   it defines `decorator(fn)`, which defines `wrapper`, and returns `decorator`.
3. In retry's wrapper: `for attempt in range(1, times + 1):`, then `try: return fn(*args, **kwargs)` and
   `except ConnectionError: if attempt == times: raise`. Only `ConnectionError` is caught, so a `ValueError` goes straight
   through. Late binding: give the lambda a default, `lambda x, i=i: x * i`.
