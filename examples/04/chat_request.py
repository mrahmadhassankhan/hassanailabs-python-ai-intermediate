import json
from dataclasses import dataclass, field
from enum import StrEnum, auto


class Role(StrEnum):
    USER = auto()
    MODEL = auto()


@dataclass
class Turn:
    role: Role
    text: str


@dataclass
class ChatRequest:
    system: str
    turns: list[Turn] = field(default_factory=list)
    temperature: float = 0.7

    def to_json(self):                                    # the body Gemini expects
        return {
            "systemInstruction": {"parts": [{"text": self.system}]},
            "contents": [{"role": t.role, "parts": [{"text": t.text}]} for t in self.turns],
            "generationConfig": {"temperature": self.temperature},
        }


@dataclass(frozen=True)
class ChatResponse:
    text: str
    total_tokens: int

    @classmethod
    def from_json(cls, data):
        part = data["candidates"][0]["content"]["parts"][0]
        return cls(part["text"], data["usageMetadata"]["totalTokenCount"])


req = ChatRequest("You are a tutor.", [Turn(Role.USER, "What is a dataclass?")], temperature=0.2)
print(json.dumps(req.to_json())[:118] + "...")
reply = {"candidates": [{"content": {"parts": [{"text": "A class that writes code for you."}]}}],
         "usageMetadata": {"totalTokenCount": 31}}
print(ChatResponse.from_json(reply))
