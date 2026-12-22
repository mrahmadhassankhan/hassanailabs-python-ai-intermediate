# Exercise 11 explained

A family of exceptions lets callers choose how much to catch: `except RateLimitError` handles one case (wait and retry),
`except AIError` handles every AI problem, and nothing else is swallowed. Extra attributes such as `status` and
`retry_after` carry the facts the handler needs, instead of hiding them inside a message string.

`error_from` returns an error object rather than raising it, so the caller decides when to raise. This is a small
factory, like the ones real SDKs use to turn HTTP status codes into exceptions.

`raise ... from e` stores the original error in `__cause__`, and the traceback shows both, with "The above exception was
the direct cause of the following exception". Without `from`, Python still keeps it in `__context__`, but the message
then suggests a second, accidental error.

`status_of` is EAFP: try the access and handle the failure, instead of checking every key first (LBYL). With nested
JSON that is shorter and avoids checking the same thing twice.

`ExceptionGroup` reports several independent failures at once, after every call has been tried; callers can split them
with `except*`. Another way: return `(results, errors)` and let the caller decide, which is simpler when partial
results are useful.
