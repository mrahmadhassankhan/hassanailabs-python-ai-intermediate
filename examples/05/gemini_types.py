from typing import TypedDict


class Part(TypedDict):
    text: str


class Content(TypedDict):
    role: str
    parts: list[Part]


class Candidate(TypedDict):
    content: Content
    finishReason: str


class GeminiReply(TypedDict):                     # the shape of a generateContent reply
    candidates: list[Candidate]


def reply_text(reply: GeminiReply) -> str:
    return reply["candidates"][0]["content"]["parts"][0]["txt"]    # a typo that only crashes later


reply: GeminiReply = {"candidates": [{"content": {"role": "model", "parts": [{"text": "Hi!"}]},
                                      "finishReason": "STOP"}]}
