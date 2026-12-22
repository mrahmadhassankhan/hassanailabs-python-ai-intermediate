# Bonus exercise 5: a typed reply cache (one solution). Check it with: mypy --strict bonus-solution.py
from typing import Protocol


class Model(Protocol):
    def generate(self, prompt: str) -> str: ...


class ReplyCache[K, V]:
    def __init__(self) -> None:
        self.data: dict[K, V] = {}

    def get(self, key: K) -> V | None:
        return self.data.get(key)

    def put(self, key: K, value: V) -> None:
        self.data[key] = value

    def __len__(self) -> int:
        return len(self.data)


def cached_ask(cache: ReplyCache[str, str], model: Model, prompt: str) -> str:
    hit = cache.get(prompt)
    if hit is not None:
        return hit
    reply = model.generate(prompt)
    cache.put(prompt, reply)
    return reply


class Echo:
    def __init__(self) -> None:
        self.calls = 0

    def generate(self, prompt: str) -> str:
        self.calls += 1
        return prompt.upper()


cache: ReplyCache[str, str] = ReplyCache()
model = Echo()
for p in ["hi", "hi", "bye"]:
    print(cached_ask(cache, model, p))
print("model calls:", model.calls, "cached:", len(cache))
