# Exercise 12: logging for model calls (review of lessons 9 to 12)
# Replace each "raise NotImplementedError". Run: python check.py
import logging
from collections import Counter
from itertools import batched


def setup_logger(name, path):
    """Return logging.getLogger(name) set to DEBUG, with ONE FileHandler that writes to path (encoding="utf-8")
    using the format "%(levelname)s %(name)s: %(message)s". Calling it twice must not add a second handler."""
    raise NotImplementedError


class RedactFilter(logging.Filter):
    """A filter that replaces every copy of `secret` in a log line with "[hidden]" and keeps the line."""

    def __init__(self, secret):
        super().__init__()
        self.secret = secret

    def filter(self, record):
        raise NotImplementedError


def log_model_call(logger, model, tokens, ms):
    """Log at INFO: "model=practice tokens=42 ms=120". Use %s / %d arguments, not an f-string."""
    raise NotImplementedError


def safe_call(logger, fn):
    """Return fn(). If it raises any Exception, log "call failed" with logger.exception and return None."""
    raise NotImplementedError


def top_labels(labels, k):
    """Review (lesson 10): the k most common labels as [(label, count), ...]."""
    raise NotImplementedError


def batch_sizes(n_items, size):
    """Review (lesson 9): the sizes of the batches of `size` made from n_items items, e.g. (5, 2) -> [2, 2, 1]."""
    raise NotImplementedError
