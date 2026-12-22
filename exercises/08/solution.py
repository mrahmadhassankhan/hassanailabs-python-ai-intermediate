# Exercise 8: context managers for AI calls (solution)
# Run: python check.py solution.py
import time
from contextlib import contextmanager


class BudgetExceeded(Exception):
    pass


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.seconds = time.perf_counter() - self.start
        return False                        # never swallow an error


@contextmanager
def temporary(settings, key, value):
    missing = key not in settings
    old = settings.get(key)
    settings[key] = value
    try:
        yield settings
    finally:
        if missing:
            del settings[key]
        else:
            settings[key] = old


class Budget:
    def __init__(self, max_tokens):
        self.max_tokens = max_tokens
        self.used = 0
        self.stopped = False

    def __enter__(self):
        return self

    def spend(self, n):
        self.used += n
        if self.used > self.max_tokens:
            raise BudgetExceeded(f"used {self.used} of {self.max_tokens} tokens")

    def __exit__(self, exc_type, exc, tb):
        if exc_type is BudgetExceeded:
            self.stopped = True
            return True                     # swallow this one error type only
        return False


def first_long(words, n):
    for word in words:
        if len(word) > n:
            break
    else:
        return None
    return word
