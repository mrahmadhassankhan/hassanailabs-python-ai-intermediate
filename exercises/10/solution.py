# Exercise 10: functools and collections for a chat app (solution)
# Run: python check.py solution.py
import heapq
from collections import Counter, OrderedDict, defaultdict, deque
from functools import lru_cache


def top_words(texts, k):
    return Counter(w for t in texts for w in t.lower().split()).most_common(k)


def group_by_user(messages):
    groups = defaultdict(list)
    for user, text in messages:
        groups[user].append(text)
    return dict(groups)


class ChatWindow:
    def __init__(self, size):
        self.messages = deque(maxlen=size)

    def add(self, message):
        self.messages.append(message)

    def as_list(self):
        return list(self.messages)


class ReplyCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)          # recently used: move it to the end
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)   # the first item is the least recently used


def best(scores, k):
    return heapq.nlargest(k, scores, key=scores.get)


def cached(fn):
    return lru_cache(maxsize=128)(fn)
