# Review: lessons 1 to 4

Answer each question first, then read the answer.

1. Why is `history = []` written in the class body a bug, and where should the list be created instead?
   **Answer:** a class attribute is shared by every object, so all of them append to the same list. Create it in
   `__init__` with `self.history = []`.
2. What does a `@classmethod` receive as its first argument, and what is it often used for?
   **Answer:** the class itself, called `cls`. It is used for alternative constructors such as `from_dict`.
3. You wrote `__eq__` in a class and now `{obj}` raises `TypeError: unhashable type`. Why, and what is the fix?
   **Answer:** defining `__eq__` sets `__hash__` to `None`. Add a `__hash__` that returns the hash of the same values
   `__eq__` compares (or use `@dataclass(frozen=True)`).
4. What does `super()` call in a class with several parents?
   **Answer:** the next class in the method resolution order (`__mro__`), which is not always the direct parent.
5. Why does `@dataclass` refuse `tags: list = []`, and what do you write instead?
   **Answer:** a list default would be shared by every object. Write `tags: list = field(default_factory=list)`.
