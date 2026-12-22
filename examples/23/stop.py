import json

import httpx

URL = "http://localhost:8765/v1beta/models/practice:streamGenerateContent?alt=sse"
prompt = "Tell me everything about Python, from its history to its future, in great detail, " * 3
pieces = []
try:
    with httpx.stream("POST", URL, json={"contents": [{"parts": [{"text": prompt}]}]},
                      headers={"x-goog-api-key": "k"}, timeout=30) as r:
        for line in r.iter_lines():
            if line.startswith("data: "):
                pieces.append(json.loads(line[6:])["candidates"][0]["content"]["parts"][0]["text"])
except KeyboardInterrupt:                                          # Ctrl+C while the answer streams in
    print(f"\nstopped by you after {len(pieces)} chunks; the connection is closed")
