"""Threads help when the program waits: here, 8 model calls of 0.3 s each."""
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import httpx

URL = "http://localhost:8765/v1beta/models/gemini-2.5-flash:generateContent"
tokens = 0
lock = threading.Lock()


def ask(question):
    global tokens
    r = httpx.post(URL, json={"contents": [{"parts": [{"text": question + " [practice:slow-0.3]"}]}]},
                   headers={"x-goog-api-key": "practice-key"}, timeout=30)
    with lock:                                            # one thread at a time changes the total
        tokens += r.json()["usageMetadata"]["totalTokenCount"]
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


questions = [f"Question {i}?" for i in range(8)]
start = time.perf_counter()
for q in questions:
    ask(q)
print(f"one by one:     {time.perf_counter() - start:.1f} s")

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=8) as pool:
    answers = list(pool.map(ask, questions))
print(f"8 threads:      {time.perf_counter() - start:.1f} s, {len(answers)} answers, {tokens} tokens in all")
