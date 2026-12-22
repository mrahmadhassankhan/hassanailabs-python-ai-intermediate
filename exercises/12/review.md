# Review: lessons 9 to 12

Answer each question first, then read the answer.

1. Why must data be sorted before `itertools.groupby`?
   **Answer:** groupby only groups items that sit next to each other; unsorted data gives the same key several times.
2. What does `@lru_cache` need from the arguments of the function it decorates?
   **Answer:** they must be hashable (strings, numbers, tuples), because they become the keys of the cache.
3. What is the difference between `raise NewError(...) from e` and a bare `raise`?
   **Answer:** `from e` raises a new error and keeps the old one as its cause; a bare `raise` re-raises the same error.
4. Why is `except Exception: pass` dangerous?
   **Answer:** it hides every error, bugs such as typos included, so the program carries on with wrong results.
5. Why write `log.info("tokens=%d", n)` instead of an f-string?
   **Answer:** the arguments are formatted only if the line is written, and filters and tools can still see them.
