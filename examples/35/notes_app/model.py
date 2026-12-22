"""The only file that talks to the model API."""
import json

import httpx
import numpy as np

from .config import settings


class ModelClient:
    def __init__(self, base_url=settings.base_url, api_key=settings.api_key):
        self.http = httpx.Client(base_url=base_url + "/v1beta", headers={"x-goog-api-key": api_key}, timeout=60)

    def embed(self, texts):
        body = {"requests": [{"content": {"parts": [{"text": t}]}} for t in texts]}
        r = self.http.post(f"/models/{settings.embed_model}:batchEmbedContents", json=body)
        r.raise_for_status()
        v = np.array([e["values"] for e in r.json()["embeddings"]], dtype=np.float32)
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    def generate(self, contents, system):
        body = {"contents": contents, "systemInstruction": {"parts": [{"text": system}]}}
        r = self.http.post(f"/models/{settings.model}:generateContent", json=body)
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]

    def stream(self, contents, system):
        body = {"contents": contents, "systemInstruction": {"parts": [{"text": system}]}}
        with self.http.stream("POST", f"/models/{settings.model}:streamGenerateContent?alt=sse", json=body) as r:
            r.raise_for_status()
            for line in r.iter_lines():
                if line.startswith("data: "):
                    yield json.loads(line[6:])["candidates"][0]["content"]["parts"][0]["text"]
