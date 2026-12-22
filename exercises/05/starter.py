# Exercise 5: add type hints until "mypy --strict starter.py" finds no issues
# The code already runs. Add the hints the comments ask for, and fix the one bug mypy points to.
# Run: python check.py   (it runs mypy for you, so install it first: pip install mypy)
from typing import Literal, Protocol, TypedDict

type Role = Literal["user", "model"]


class Message(TypedDict):
    # TODO: two keys: role (a Role) and text (a str)
    pass


def make_message(role, text):
    # TODO: hints: role is a Role, text is a str, and it returns a Message
    return {"role": role, "text": text}


def last_user_text(messages):
    # TODO: hints: a list of Message in; a str or None out
    # BUG: when there is no user message it must return None, not ""
    for m in reversed(messages):
        if m["role"] == "user":
            return m["text"]
    return ""


class Model(Protocol):
    # TODO: one method, generate, that takes a str prompt and returns a str (write ... as its body)
    pass


def ask_all(model, prompts):
    # TODO: hints: model is a Model, prompts is a list of str, and it returns a dict from str to str
    return {p: model.generate(p) for p in prompts}


def first(items, default):
    # TODO: make it generic: def first[T](items: list[T], default: T) -> T
    return items[0] if items else default
