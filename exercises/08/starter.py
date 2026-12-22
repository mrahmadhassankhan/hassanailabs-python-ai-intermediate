# Exercise 8: context managers for AI calls (review of lessons 5 to 8)
# Replace each "raise NotImplementedError". Run: python check.py
import time
from contextlib import contextmanager


class BudgetExceeded(Exception):
    pass


class Timer:
    """with Timer() as t: ...   afterwards t.seconds holds how long the block took (use time.perf_counter).
    It must NOT swallow errors."""

    def __enter__(self):
        raise NotImplementedError

    def __exit__(self, exc_type, exc, tb):
        raise NotImplementedError


@contextmanager
def temporary(settings, key, value):
    """Set settings[key] = value inside the with block, and put the old value back afterwards, even after an error.
    If the key did not exist before, remove it afterwards."""
    raise NotImplementedError
    yield


class Budget:
    """with Budget(100) as b: b.spend(30) ...
    spend(n) adds n to b.used; if b.used goes over max_tokens it raises BudgetExceeded.
    __exit__ swallows ONLY BudgetExceeded (return True for it) and then sets b.stopped = True."""

    def __init__(self, max_tokens):
        self.max_tokens = max_tokens
        self.used = 0
        self.stopped = False

    def __enter__(self):
        raise NotImplementedError

    def spend(self, n):
        raise NotImplementedError

    def __exit__(self, exc_type, exc, tb):
        raise NotImplementedError


def first_long(words, n):
    """Return the first word longer than n characters, or None. Use a for loop with an else block."""
    raise NotImplementedError
