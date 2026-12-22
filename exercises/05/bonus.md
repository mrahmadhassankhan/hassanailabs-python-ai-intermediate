# Bonus exercise 5: a typed reply cache

Write a generic class `ReplyCache[K, V]` with `get(self, key: K) -> V | None`, `put(self, key: K, value: V) -> None`
and `__len__(self) -> int`, keeping the data in `self.data: dict[K, V]`. Then write a function
`cached_ask(cache: ReplyCache[str, str], model: Model, prompt: str) -> str` that returns the cached reply when there
is one, and otherwise asks the model and stores the reply.

Run `mypy --strict bonus-solution.py` on your file until it finds no issues, and add one line that is wrong on purpose,
such as `cache.put(1, "x")`, to see mypy refuse it. A solution is in `bonus-solution.py`.
