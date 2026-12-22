# Exercise 7: closures and decorators for an AI app (solution)
# Run: python check.py solution.py
from functools import wraps

CALLS = []      # log_calls adds one entry here per call
TOOLS = {}      # tool adds functions here, by name


def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def log_calls(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        CALLS.append((fn.__name__, args))
        return fn(*args, **kwargs)
    return wrapper


def retry(times):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise
        return wrapper
    return decorator


def tool(fn):
    TOOLS[fn.__name__] = fn
    return fn


def make_scalers():
    return [lambda x, i=i: x * i for i in range(3)]
