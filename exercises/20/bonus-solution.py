# Bonus 20: one script for the practice server and the real API.
#   practice:  AI_BASE_URL=http://localhost:8765 GEMINI_API_KEY=x AI_MODEL=practice python bonus-solution.py
#   real:      GEMINI_API_KEY=your-key python bonus-solution.py
import os

import httpx

from solution import build_request, read_reply

base = os.getenv("AI_BASE_URL") or "https://generativelanguage.googleapis.com"
model = os.getenv("AI_MODEL", "gemini-2.5-flash")
client = httpx.Client(base_url=f"{base}/v1beta", headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, timeout=60)

prompt = "Give a one-word name for a cat."
counted = client.post(f"/models/{model}:countTokens", json={"contents": [{"parts": [{"text": prompt}]}]}).json()
print("countTokens:", counted["totalTokens"])
for temperature in (0.0, 1.0):
    for _ in range(3):
        r = client.post(f"/models/{model}:generateContent", json=build_request(prompt, temperature=temperature))
        r.raise_for_status()
        text, tokens = read_reply(r.json())
        print(f"temperature {temperature}: {text.strip()!r} ({tokens} tokens)")
