# Exercise 5 explained

Type hints do nothing when the program runs: Python stores them in `__annotations__` and moves on. Their value comes from
tools. `mypy --strict` reads them and checks every call without running the code, and editors such as VS Code use them
for autocomplete and red underlines.

`TypedDict` describes a dictionary with fixed keys, which is exactly what JSON from an API is. With `Message` typed,
mypy knows that `m["role"]` is a `Role` and that `m["txt"]` is a typo.

`str | None` tells every caller "this may be None", and mypy then forces them to check before using the text. The old
version returned `""`, which looks like a real (empty) answer and hides the fact that no user spoke.

`Model` is a Protocol: structural typing. Any class with a matching `generate` method fits, without inheriting from
anything, which is duck typing that mypy can check. A fake model in a test fits just like a real client.

`first[T]` is generic: `T` stands for whatever the list holds, so `first([5, 6], 0)` is known to return an `int`.

Another way, for Python before 3.12: `T = TypeVar("T")` and `def first(items: list[T], default: T) -> T:`, and
`Role = Literal["user", "model"]` without the `type` keyword.
