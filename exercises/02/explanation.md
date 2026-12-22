# Exercise 2 explained

Python's operators and built-in functions call special methods: `len(p)` calls `p.__len__()`, `p + q` calls
`p.__add__(q)`, `"x" in p` calls `p.__contains__("x")`, `p[1:3]` calls `p.__getitem__(slice(1, 3, None))`, and
`if p:` calls `p.__bool__()`. Writing these methods makes your class feel like a built-in type.

`__add__` returns `NotImplemented` (a special value, not an error) for types it does not know. Python then tries the
other object's `__radd__`, and only if that also fails it raises `TypeError: unsupported operand type(s)`. Returning a
NEW Prompt instead of changing `self` keeps prompts safe to share.

`__eq__` and `__hash__` go together. A set or a dict first compares hashes, then uses `==`. If you define `__eq__`
alone, Python sets `__hash__` to `None` and the objects become unhashable. The rule: equal objects must have equal
hashes, which `hash(self.text)` guarantees. That is what lets a Prompt be a key in a cache of model replies.

Another way: make Prompt a frozen dataclass (lesson 4) with one field `text`. It writes `__repr__`, `__eq__` and
`__hash__` for you; you still write `__len__`, `__add__`, `__contains__`, `__getitem__` and `__bool__`.
