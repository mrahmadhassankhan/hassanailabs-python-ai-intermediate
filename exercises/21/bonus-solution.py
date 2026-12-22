# Bonus 21: three calls to the practice server at once. Start it first: python practice/practice_ai.py
import asyncio

import httpx

from solution import Timer

URL = "http://localhost:8765/v1beta/models/practice:generateContent"


async def ask(client, prompt):
    body = {"contents": [{"parts": [{"text": prompt + " [practice:slow-1]"}]}]}
    r = await client.post(URL, json=body, headers={"x-goog-api-key": "k"})
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


async def main():
    questions = ["What is RAG?", "What is a token?", "What is an agent?"]
    async with httpx.AsyncClient(timeout=10) as client:
        async with Timer() as together:
            await asyncio.gather(*(ask(client, q) for q in questions))
        async with Timer() as one_by_one:
            for q in questions:
                await ask(client, q)
    print(f"gather: {together.seconds:.1f} s, one by one: {one_by_one.seconds:.1f} s")


asyncio.run(main())
