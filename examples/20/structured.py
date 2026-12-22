import json
from dataclasses import dataclass

import httpx

from settings import BASE_URL, KEY, MODEL

SCHEMA = {                                                   # the shape the reply MUST have
    "type": "OBJECT",
    "properties": {"label": {"type": "STRING", "enum": ["billing", "shipping", "account", "other"]},
                   "confidence": {"type": "NUMBER"}},
    "required": ["label", "confidence"],
}


@dataclass
class Triage:
    label: str
    confidence: float

    def __post_init__(self):
        if self.label not in SCHEMA["properties"]["label"]["enum"]:
            raise ValueError(f"unknown label {self.label!r}")


def triage(message):
    body = {"contents": [{"parts": [{"text": f"Labels: billing, shipping, account, other\nMessage: {message}"}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": SCHEMA}}
    r = httpx.post(f"{BASE_URL}/v1beta/models/{MODEL}:generateContent", json=body,
                   headers={"x-goog-api-key": KEY}, timeout=60)
    r.raise_for_status()
    text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    return Triage(**json.loads(text))                       # JSON text -> checked Python object


for message in ["I was charged twice this month", "My parcel is late", "Can you write me a poem?"]:
    print(triage(message))
