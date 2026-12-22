# Exercise 12: logging for model calls (solution)
# Run: python check.py solution.py
import logging
from collections import Counter
from itertools import batched


def setup_logger(name, path):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:                       # do not add a second handler
        handler = logging.FileHandler(path, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
        logger.addHandler(handler)
    return logger


class RedactFilter(logging.Filter):
    def __init__(self, secret):
        super().__init__()
        self.secret = secret

    def filter(self, record):
        message = record.getMessage()             # the message with its %s arguments filled in
        record.msg, record.args = message.replace(self.secret, "[hidden]"), ()
        return True


def log_model_call(logger, model, tokens, ms):
    logger.info("model=%s tokens=%d ms=%d", model, tokens, ms)


def safe_call(logger, fn):
    try:
        return fn()
    except Exception:
        logger.exception("call failed")
        return None


def top_labels(labels, k):
    return Counter(labels).most_common(k)


def batch_sizes(n_items, size):
    return [len(b) for b in batched(range(n_items), size)]
