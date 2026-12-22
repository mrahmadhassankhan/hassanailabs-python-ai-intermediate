from collections import ChainMap, Counter, OrderedDict, defaultdict, deque

words = "the model answers the question and the user reads the answer".split()
counts = Counter(words)
print(counts.most_common(2), counts["model"], counts["pizza"])
print(Counter("aab") + Counter("abc"))                   # counters add up

by_user = defaultdict(list)                              # a missing key starts as []
for user, text in [("sara", "hi"), ("ali", "hello"), ("sara", "refund?")]:
    by_user[user].append(text)
print(dict(by_user))

recent = deque(maxlen=3)                                 # keeps only the last 3
for i in range(1, 6):
    recent.append(f"msg {i}")
print(list(recent))

lru = OrderedDict(a=1, b=2, c=3)
lru.move_to_end("a")                                     # "a" was just used
lru.popitem(last=False)                                  # drop the least recently used: "b"
print(list(lru))

defaults = {"model": "flash", "temperature": 0.7}
user_settings = {"temperature": 0.2}
settings = ChainMap(user_settings, defaults)             # look in the first dict, then the next
print(settings["model"], settings["temperature"])


class Prompts(dict):
    def __missing__(self, key):                          # called when a key is not found
        return f"(no prompt named {key})"


print(Prompts(summary="Summarise this:")["translate"])
print(list({"b": 1, "a": 2, "c": 3}))                    # dicts keep insertion order
