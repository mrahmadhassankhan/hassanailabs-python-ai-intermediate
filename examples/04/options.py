from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)                       # immutable, so hashable: a good dict key
class CacheKey:
    model: str
    prompt: str


@dataclass(order=True)                        # <, >, sorted() compare the fields in order
class Score:
    accuracy: float
    model: str


@dataclass(kw_only=True, slots=True)          # every argument by name; small objects
class Settings:
    temperature: float = 0.7
    max_tokens: int = 256


cache = {CacheKey("practice", "hi"): "Hello!"}
print(cache[CacheKey("practice", "hi")])
try:
    CacheKey("practice", "hi").prompt = "bye"
except FrozenInstanceError as e:
    print("Refused:", e)
print(sorted([Score(0.91, "pro"), Score(0.74, "flash"), Score(0.88, "lite")]))
print(Settings(max_tokens=64))
