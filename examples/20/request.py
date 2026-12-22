import json

import httpx

from settings import BASE_URL, KEY, MODEL

body = {
    "systemInstruction": {"parts": [{"text": "You are a patient teacher. Answer in one short sentence."}]},
    "contents": [                                            # the conversation so far, oldest first
        {"role": "user", "parts": [{"text": "My name is Ahmad."}]},
        {"role": "model", "parts": [{"text": "Nice to meet you, Ahmad."}]},
        {"role": "user", "parts": [{"text": "What is my name?"}]},
    ],
    "generationConfig": {"temperature": 0.2, "maxOutputTokens": 200},   # less random, and a length limit
}
r = httpx.post(f"{BASE_URL}/v1beta/models/{MODEL}:generateContent", json=body,
               headers={"x-goog-api-key": KEY}, timeout=60)
r.raise_for_status()
data = r.json()
print(data["candidates"][0]["content"]["parts"][0]["text"])
print(data["candidates"][0]["finishReason"], json.dumps(data["usageMetadata"]))
