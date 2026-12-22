# Exercise 6: generators for streaming and batching AI data
# Replace each "raise NotImplementedError". Run: python check.py


def read_prompts(path):
    """A GENERATOR: open the file (encoding="utf-8") and yield each line with spaces stripped,
    skipping empty lines and lines that start with "#". Read the file line by line (for line in f)."""
    raise NotImplementedError


def batches(items, size):
    """A GENERATOR: yield lists of `size` items from any iterable (even an endless one);
    the last list may be shorter. Never turn `items` into a list first."""
    raise NotImplementedError


def merge(*streams):
    """A GENERATOR: yield everything from the first stream, then the second, and so on. Use yield from."""
    raise NotImplementedError


class Backoff:
    """An ITERATOR class: the waits before each retry of a busy AI server.
    Backoff(4) gives 1, 2, 4, 8 and then stops: each wait doubles, and there are `tries` of them.
    Write __init__, __iter__ (return self) and __next__ (raise StopIteration when done)."""

    def __init__(self, tries):
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError

    def __next__(self):
        raise NotImplementedError
