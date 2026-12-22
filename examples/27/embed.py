import os

import httpx

BASE = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-001")
client = httpx.Client(base_url=f"{BASE}/v1beta", headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}, timeout=30)


def embed(text):
    """One text -> one vector (a list of floats)."""
    r = client.post(f"/models/{MODEL}:embedContent", json={"content": {"parts": [{"text": text}]}})
    r.raise_for_status()
    return r.json()["embedding"]["values"]


v = embed("I want my money back")
print(len(v), "numbers:", v[:5])
