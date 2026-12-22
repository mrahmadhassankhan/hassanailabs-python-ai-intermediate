# Exercise 8 explained

`with` guarantees that `__exit__` runs, however the block ends: normally, through `return`, or through an exception.
That makes it the right place for clean-up such as closing files, releasing locks, restoring settings and recording how
long a model call took.

`Timer.__exit__` returns `False`, so errors keep travelling up to the caller. Swallowing errors by accident is a classic
bug; `Budget` swallows exactly one type, on purpose, so the program stops spending tokens and carries on.

`@contextmanager` turns a generator into a context manager: the code before `yield` is the start, the code after it is
the end. The `try`/`finally` is essential: without it, an error inside the `with` block would skip the clean-up and
leave the setting changed.

`for ... else` runs the `else` only when the loop finished without `break`, which is a neat way to say "nothing was
found". Another way: `return next((w for w in words if len(w) > n), None)`, a generator expression from lesson 6.
