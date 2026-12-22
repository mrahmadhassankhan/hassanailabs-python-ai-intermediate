# Bonus exercise 13: find every provider by itself

Write `discover()` that returns a dict `{name: Provider object}` for EVERY module in the `providers` package, without
listing their names in your code. Use `pkgutil.iter_modules(providers.__path__)` to list the modules and
`importlib.import_module` to load each one. Then add a third provider file, `providers/reverse.py`, whose reply is
the prompt backwards, and check that `discover()` finds it without any other change.

A solution is in `bonus-solution.py`.
