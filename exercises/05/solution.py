# Exercise 5: add type hints until "mypy --strict solution.py" finds no issues (solution)
# Run: python check.py solution.py
from typing import Literal, Protocol, TypedDict

type Role = Literal["user", "model"]


class Message(TypedDict):
    role: Role
    text: str


def make_message(role: Role, text: str) -> Message:
    return {"role": role, "text": text}


def last_user_text(messages: list[Message]) -> str | None:
    for m in reversed(messages):
        if m["role"] == "user":
            return m["text"]
    return None


class Model(Protocol):
    def generate(self, prompt: str) -> str: ...


def ask_all(model: Model, prompts: list[str]) -> dict[str, str]:
    return {p: model.generate(p) for p in prompts}


def first[T](items: list[T], default: T) -> T:
    return items[0] if items else default
