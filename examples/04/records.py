from dataclasses import asdict, dataclass, field, replace


@dataclass
class Message:
    role: str
    text: str
    tokens: int = 0                                # a default value
    tags: list[str] = field(default_factory=list)  # a NEW list for every Message

    def __post_init__(self):                       # runs right after the generated __init__
        if self.role not in ("user", "model"):
            raise ValueError(f"bad role {self.role!r}")
        self.tokens = self.tokens or len(self.text) // 4 + 1


m = Message("user", "What is a dataclass?")
print(m)                                           # __repr__ is written for you
print(m == Message("user", "What is a dataclass?"))   # and __eq__
print(asdict(m))                                   # a dict, ready for json.dumps
print(replace(m, text="And a frozen one?"))        # a copy with one field changed
