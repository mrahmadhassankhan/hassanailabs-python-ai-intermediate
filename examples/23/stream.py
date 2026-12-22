import json
import time

import httpx

URL = "http://localhost:8765/v1beta/models/practice:streamGenerateContent?alt=sse"


def stream(prompt):
    """Yield the text of each chunk as it arrives."""
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    with httpx.Client(timeout=30) as client:
        with client.stream("POST", URL, json=body, headers={"x-goog-api-key": "k"}) as r:
            r.raise_for_status()
            for line in r.iter_lines():
                if line.startswith("data: "):                       # each event is one "data: {json}" line
                    chunk = json.loads(line.removeprefix("data: "))
                    yield chunk["candidates"][0]["content"]["parts"][0]["text"]


start = time.perf_counter()
first = None
pieces = []
for text in stream("Explain in one line what a token is"):
    if first is None:
        first = time.perf_counter() - start                       # time to the first token
    print(text, end="", flush=True)                               # show it NOW, no newline
    pieces.append(text)
print()
answer = "".join(pieces)                                          # keep the whole answer too
print(f"first token after {first:.2f} s, all {len(pieces)} chunks after {time.perf_counter() - start:.2f} s")
print(len(answer), "characters kept")
