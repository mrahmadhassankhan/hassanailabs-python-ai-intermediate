# Exercise 4: typed records for an AI evaluation set (review of lessons 1 to 4)
# Replace each "raise NotImplementedError" and each TODO. Run: python check.py
from dataclasses import asdict, dataclass, field
from enum import StrEnum


class Label(StrEnum):
    # TODO: three members, BILLING, SHIPPING and OTHER, whose values are "billing", "shipping" and "other"
    pass


@dataclass(frozen=True)
class Example:
    """One test message with the label a good model should give it.
    Fields: text (str), label (Label), tags (a tuple of str, empty by default).
    __post_init__: if text is empty or only spaces, raise ValueError("text must not be empty")."""
    text: str = ""  # TODO: replace this line with the three fields


@dataclass
class EvalRun:
    """model (str), and examples: a list of Example that is NEW for every EvalRun (use field)."""
    model: str = ""  # TODO: add the examples field

    def accuracy(self, predictions):
        """predictions is a list of labels (strings), one per example, in order.
        Return the share that equals the example's label, rounded to 2 places; 0.0 when there are no examples."""
        raise NotImplementedError

    def report(self):
        """Return asdict(self) with the examples left out: {"model": ..., "size": number of examples}."""
        raise NotImplementedError


def route(example):
    """Use match/case with class patterns:
    - an Example whose label is Label.BILLING -> "billing team"
    - any Example whose text contains "urgent" (a guard) -> "priority queue"
    - anything else -> "general queue" """
    raise NotImplementedError
