# Exercise 4 hints

1. Enum members are class attributes: `BILLING = "billing"` (or `BILLING = auto()`, which gives the lower-case name in
   a StrEnum). Dataclass fields are annotated class attributes: `text: str`, `label: Label`,
   `tags: tuple[str, ...] = ()`. A tuple is a safe default because it can never change.
2. `__post_init__(self)` runs after the generated `__init__`: `if not self.text.strip(): raise ValueError(...)`.
   For the list, write `examples: list[Example] = field(default_factory=list)`.
3. `accuracy`: `sum(p == e.label for p, e in zip(predictions, self.examples))` counts the matches (True counts as 1).
   `route`: `case Example(label=Label.BILLING):`, then `case Example(text=text) if "urgent" in text:`, then `case _:`.
