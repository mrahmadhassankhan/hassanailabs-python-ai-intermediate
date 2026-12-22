import os

import httpx


class GeminiClient:
    """A small client for the Gemini REST API. The same code talks to the practice server or to Google."""

    def __init__(self, key=None, base_url=None, model="gemini-2.5-flash", timeout=30.0, transport=None):
        base_url = base_url or os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
        self.model = model
        self.http = httpx.Client(base_url=f"{base_url}/v1beta", timeout=timeout, transport=transport,
                                 headers={"x-goog-api-key": key or os.getenv("GEMINI_API_KEY", "")})

    def _post(self, action, body):
        r = self.http.post(f"/models/{self.model}:{action}", json=body)
        r.raise_for_status()
        return r.json()

    def generate(self, prompt, system=None):
        body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
        if system:
            body["systemInstruction"] = {"parts": [{"text": system}]}
        data = self._post("generateContent", body)
        return data["candidates"][0]["content"]["parts"][0]["text"]

    def count_tokens(self, prompt):
        return self._post("countTokens", {"contents": [{"parts": [{"text": prompt}]}]})["totalTokens"]


if __name__ == "__main__":
    ai = GeminiClient(key="practice-key", base_url="http://localhost:8765", model="practice")
    print(ai.generate("What is a client class?"))
    print(ai.count_tokens("What is a client class?"), "tokens")
