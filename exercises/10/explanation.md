# Exercise 10 explained

`collections` has containers for jobs you would otherwise code by hand. `Counter` counts, `defaultdict` gives missing
keys a starting value, `deque(maxlen=...)` is a list that throws away its oldest items, which is exactly a chat window:
the most recent messages a model can see. `OrderedDict` remembers order and can move keys, which is all an LRU (least
recently used) cache needs.

`heapq.nlargest(k, ...)` finds the top k without sorting everything, which matters when you score thousands of notes
for retrieval and only want the best three.

`lru_cache` is a decorator from `functools`; `lru_cache(maxsize=128)(fn)` is what `@lru_cache(maxsize=128)` does. It
keys the cache on the arguments, so they must be hashable (strings and tuples work, lists do not). Caching identical
prompts saves time and quota, but only use it where the same input should give the same output: with a high
temperature, users may expect a fresh answer.

Another way to write `ReplyCache`: `functools.lru_cache` itself, or a plain `dict`, which also keeps insertion order
(`next(iter(d))` is the oldest key), with `d.pop(key)` and re-inserting to mark a key as used.
