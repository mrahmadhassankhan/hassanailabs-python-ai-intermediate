# Bonus 23: a streaming terminal chat. Start the practice server first: python practice/practice_ai.py
import time

import httpx

from solution import stream_text

client = httpx.Client(base_url="http://localhost:8765/v1beta", headers={"x-goog-api-key": "k"}, timeout=60)
history = []
while True:
    question = input("You: ").strip()
    if not question:
        break
    print("AI: ", end="", flush=True)
    start, first, pieces = time.perf_counter(), None, []
    try:
        for piece in stream_text(client, question):
            first = first or time.perf_counter() - start
            print(piece, end="", flush=True)
            pieces.append(piece)
    except KeyboardInterrupt:
        print(" [stopped]", end="")
    history.append((question, "".join(pieces)))
    print(f"\n(first piece after {first or 0:.2f} s)")
print(f"{len(history)} questions in this chat.")
