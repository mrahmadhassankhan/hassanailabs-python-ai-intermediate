import asyncio
import time

import httpx

URL = "http://localhost:8765/v1beta/models/practice:generateContent"


async def ask(client, prompt):
    body = {"contents": [{"parts": [{"text": prompt + " [practice:slow-1]"}]}]}     # each answer takes 1 second
    r = await client.post(URL, json=body, headers={"x-goog-api-key": "k"})
    return r.json()["candidates"][0]["content"]["parts"][0]["text"].replace(" [practice:slow-1]", "")


async def main():
    async with httpx.AsyncClient(timeout=10) as client:
        questions = ["What is RAG?", "What is a token?", "What is an agent?"]
        start = time.perf_counter()
        answers = await asyncio.gather(*(ask(client, q) for q in questions))
        print(f"3 calls in {time.perf_counter() - start:.1f} s")
        for a in answers:
            print(" ", a)


asyncio.run(main())
