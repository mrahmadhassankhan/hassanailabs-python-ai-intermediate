# Exercise 4 explained

`@dataclass` reads the annotated class attributes and writes `__init__`, `__repr__` and `__eq__` for you. With
`frozen=True` it also blocks assignment and writes `__hash__`, so an `Example` can sit in a set or be a dict key, and
nobody can change a test case by accident in the middle of an evaluation.

A mutable default such as `[]` is refused by dataclasses with a clear error, because it would be shared (the trap from
lesson 1). `field(default_factory=list)` calls `list()` for every new object.

`Label` is a `StrEnum`, so its members are real strings: `Label.BILLING == "billing"` is True, and the labels a model
returns as text compare directly with them. `asdict` turns the dataclass, and the dataclasses inside it, into plain
dicts and lists, ready for `json.dumps`.

`match` with class patterns checks the type and the attributes in one line. `Example(label=Label.BILLING)` matches an
Example whose label equals BILLING; `Example(text=text) if "urgent" in text` captures the text and then tests it with a
guard. Order matters: the first case that matches wins.

Another way to write `accuracy`: `statistics.mean(p == e.label for ...)` gives the same share when there are examples.
