# Bonus exercise 11: retry only what deserves it

Write `ask_with_retries(call, tries=3)`. It calls `call()`; on `RateLimitError` it waits `retry_after` seconds (use a
small value in tests) and tries again; on `ServerError` it tries again at once; on `AuthError` it stops immediately,
because retrying a bad key is pointless. If every try fails, raise the last error with a note added with `add_note`
that says how many tries were made.

Test it with a fake call that raises `RateLimitError(retry_after=0.01)` twice and then returns "ok".
A solution is in `bonus-solution.py`.
