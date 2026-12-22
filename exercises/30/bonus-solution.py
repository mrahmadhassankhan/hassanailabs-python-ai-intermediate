"""Bonus 30 (solution). Run: python bonus-solution.py   (it tests itself with TestClient)"""
import json
import os
import time
from collections import defaultdict, deque

import httpx
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient

from solution import SummariseIn, get_key

app = FastAPI()
calls = defaultdict(deque)


def limit_requests(request: Request, per_minute: int = 5):
    now, seen = time.monotonic(), calls[request.client.host]
    while seen and now - seen[0] > 60:
        seen.popleft()
    if len(seen) >= per_minute:
        raise HTTPException(429, "too many requests: wait a minute")
    seen.append(now)


@app.post("/summarise/stream", dependencies=[Depends(limit_requests)])
def summarise_stream(req: SummariseIn, key: str = Depends(get_key)):
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    body = {"contents": [{"parts": [{"text": f"Summarise in {req.sentences} sentences. Text: {req.text}"}]}]}

    def pieces():
        with httpx.stream("POST", f"{base}/v1beta/models/gemini-2.5-flash:streamGenerateContent?alt=sse",
                          json=body, headers={"x-goog-api-key": key}, timeout=60) as r:
            for line in r.iter_lines():
                if line.startswith("data: "):
                    yield json.loads(line[6:])["candidates"][0]["content"]["parts"][0]["text"]
    return StreamingResponse(pieces(), media_type="text/plain")


if __name__ == "__main__":
    client = TestClient(app)
    text = {"text": "Python is a language. It is popular. It runs AI.", "sentences": 2}
    print(client.post("/summarise/stream", json=text).text)
    print([client.post("/summarise/stream", json=text).status_code for _ in range(5)])
