# Exercise 4: typed records for an AI evaluation set (solution)
# Run: python check.py solution.py
from dataclasses import asdict, dataclass, field
from enum import StrEnum


class Label(StrEnum):
    BILLING = "billing"
    SHIPPING = "shipping"
    OTHER = "other"


@dataclass(frozen=True)
class Example:
    text: str
    label: Label
    tags: tuple[str, ...] = ()

    def __post_init__(self):
        if not self.text.strip():
            raise ValueError("text must not be empty")


@dataclass
class EvalRun:
    model: str
    examples: list[Example] = field(default_factory=list)

    def accuracy(self, predictions):
        if not self.examples:
            return 0.0
        right = sum(p == e.label for p, e in zip(predictions, self.examples))
        return round(right / len(self.examples), 2)

    def report(self):
        data = asdict(self)
        return {"model": data["model"], "size": len(data["examples"])}


def route(example):
    match example:
        case Example(label=Label.BILLING):
            return "billing team"
        case Example(text=text) if "urgent" in text:
            return "priority queue"
        case _:
            return "general queue"
