# Bonus exercise 14: is my environment ready for the AI app?

Write `check_environment(requirements)` that takes a list such as `["httpx>=0.28", "numpy>=2.0", "nothere>=1.0"]` and
prints one line per package: `OK`, `TOO OLD (have X)` or `MISSING`. Use `importlib.metadata.version(name)` to read the
installed version (it raises `importlib.metadata.PackageNotFoundError` when the package is not installed), and your
`parse_requirement` and `allows` from the exercise. This is what `pip check` does for installed packages.

A solution is in `bonus-solution.py`.
