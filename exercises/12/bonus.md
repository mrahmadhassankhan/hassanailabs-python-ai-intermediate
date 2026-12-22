# Bonus exercise 12: a JSON Lines log of model calls

Write a `JsonFormatter` that turns each record into one JSON line with `time` (from `record.created`), `level`,
`message`, and any fields passed as `extra={"call": {...}}`. Then write `summarise(path)` that reads the file back and
returns the number of calls, the total tokens and the slowest call's milliseconds.

Log five fake calls with different token counts and times, then print the summary. Lesson 26 does the same analysis with
pandas. A solution is in `bonus-solution.py`.
