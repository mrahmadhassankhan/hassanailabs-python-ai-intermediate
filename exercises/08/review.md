# Review: lessons 5 to 8

Answer each question first, then read the answer.

1. Does Python check type hints when the program runs? What does?
   **Answer:** no. Python only stores them. A checker such as mypy reads them without running the code.
2. What is the difference between `list[str] | None` and `list[str]`?
   **Answer:** the first may also be `None`, so mypy makes you check for `None` before using it as a list.
3. Why does `next(range(3))` fail, while `next(iter(range(3)))` works?
   **Answer:** `range` is iterable but not an iterator; `iter()` makes an iterator from it.
4. Why should a decorator's wrapper use `@functools.wraps(fn)`?
   **Answer:** so the wrapper keeps the original function's name and docstring (for `help()`, logs and tracebacks).
5. What does `__exit__` returning `True` do?
   **Answer:** it swallows the exception that happened inside the `with` block. Return `False` (or nothing) to let it
   continue.
