# Bonus exercise 18: a log-line parser with re.VERBOSE

Write one compiled pattern, with `re.VERBOSE` and comments, that reads lines such as
`2026-12-21 14:05:09 INFO model=gemini-2.5-flash tokens=812 ms=930 status=200` into named groups (date, time, level,
model, tokens, ms, status). Use it with `finditer` over a multi-line log (with `re.MULTILINE` and `^`), and print the
average ms per model and every line whose status is not 200.

A solution is in `bonus-solution.py`.
