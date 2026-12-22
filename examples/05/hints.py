from typing import Callable, ClassVar, Final, Literal

type Role = Literal["user", "model"]                  # a type alias (Python 3.12+)
MAX_TOKENS: Final = 1024                              # a constant: mypy refuses a new value


def build(history: list[tuple[Role, str]], system: str | None = None) -> str:
    lines = [system] if system else []                # str | None: a str, or None
    lines += [f"{role}: {text}" for role, text in history]
    return "\n".join(lines)


def apply(fn: Callable[[str], str], texts: list[str]) -> list[str]:
    return [fn(t) for t in texts]                     # fn takes a str and returns a str


def parse_limit(value: int | str) -> int:             # a union: int or str
    return value if isinstance(value, int) else int(value)


class Counter:
    calls: ClassVar[int] = 0                          # belongs to the class, not each object
    seen: dict[str, int]                              # an instance attribute, set in __init__

    def __init__(self) -> None:
        self.seen = {}


print(build([("user", "Hi"), ("model", "Hello!")], system="Be brief."))
print(apply(str.upper, ["a", "b"]), parse_limit("256"), MAX_TOKENS)
