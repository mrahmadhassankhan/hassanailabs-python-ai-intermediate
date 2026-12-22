# Exercise 7: closures and decorators for an AI app
# Replace each "raise NotImplementedError". Run: python check.py
from functools import wraps

CALLS = []      # log_calls adds one entry here per call
TOOLS = {}      # tool adds functions here, by name


def make_counter():
    """Return a function that returns 1, then 2, then 3, ... each time it is called (use nonlocal)."""
    raise NotImplementedError


def log_calls(fn):
    """A decorator: before calling fn, append (fn.__name__, args) to CALLS. Keep fn's name with @wraps."""
    raise NotImplementedError


def retry(times):
    """A decorator FACTORY: the decorated function is tried up to `times` times while it raises
    ConnectionError. Return the first result. If the last try also fails, let that error through."""
    raise NotImplementedError


def tool(fn):
    """A registration decorator: store fn in TOOLS under its name, and return fn unchanged."""
    raise NotImplementedError


def make_scalers():
    """Return three functions: the first multiplies by 0, the second by 1, the third by 2.
    This version has the late binding bug: all three multiply by 2. Fix it."""
    return [lambda x: x * i for i in range(3)]
