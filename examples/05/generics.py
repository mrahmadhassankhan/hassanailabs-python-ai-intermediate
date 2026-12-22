from typing import Any, Protocol, Self, cast, overload


def first[T](items: list[T], default: T) -> T:        # T is whatever type the list holds
    return items[0] if items else default


class Generator(Protocol):                            # any class with this method fits
    def generate(self, prompt: str) -> str: ...


class Echo:                                           # no inheritance needed
    def generate(self, prompt: str) -> str:
        return prompt


def ask(model: Generator, question: str) -> str:
    return model.generate(question)


class Chat:
    def __init__(self) -> None:
        self.lines: list[str] = []

    def add(self, line: str) -> Self:                 # returns the same type, for chaining
        self.lines.append(line)
        return self


@overload
def size(x: str) -> int: ...
@overload
def size(x: list[str]) -> list[int]: ...
def size(x: str | list[str]) -> int | list[int]:      # one function, two precise signatures
    return len(x) if isinstance(x, str) else [len(s) for s in x]


raw: Any = {"text": "hi"}                             # Any: mypy stops checking
data = cast(dict[str, str], raw)                      # cast: "trust me", no check at run time
print(first([3, 1, 2], 0), first([], "none"), ask(Echo(), "duck typing, typed"))
print(len(Chat().add("a").add("b").lines), size("four"), size(["a", "bb"]), data["text"])
