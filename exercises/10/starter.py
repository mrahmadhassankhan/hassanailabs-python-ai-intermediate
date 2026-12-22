# Exercise 10: functools and collections for a chat app
# Replace each "raise NotImplementedError". Run: python check.py
import heapq
from collections import Counter, OrderedDict, defaultdict, deque
from functools import lru_cache


def top_words(texts, k):
    """The k most common lower-case words in all texts, as [(word, count), ...] (use Counter)."""
    raise NotImplementedError


def group_by_user(messages):
    """messages: [(user, text), ...] -> {user: [texts in order]} (use defaultdict(list); return a plain dict)."""
    raise NotImplementedError


class ChatWindow:
    """Keeps only the last `size` messages (use a deque with maxlen)."""

    def __init__(self, size):
        raise NotImplementedError

    def add(self, message):
        raise NotImplementedError

    def as_list(self):
        raise NotImplementedError


class ReplyCache:
    """An LRU cache built on OrderedDict. get(key) returns the value or None and marks the key as recently used.
    put(key, value) stores it; when more than `capacity` keys are stored, drop the LEAST recently used one."""

    def __init__(self, capacity):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


def best(scores, k):
    """scores: {name: score}. Return the k names with the highest scores, best first (heapq.nlargest)."""
    raise NotImplementedError


def cached(fn):
    """Return fn wrapped by functools.lru_cache(maxsize=128), so a repeated call does not call fn again."""
    raise NotImplementedError
