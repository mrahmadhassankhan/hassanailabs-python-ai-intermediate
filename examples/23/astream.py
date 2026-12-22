import asyncio
import json

import httpx

URL = "http://localhost:8765/v1beta/models/practice:streamGenerateContent?alt=sse"


async def stream(client, prompt):
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    async with client.stream("POST", URL, json=body, headers={"x-goog-api-key": "k"}) as r:
        async for line in r.aiter_lines():                       # the async version of iter_lines
            if line.startswith("data: "):
                yield json.loads(line[6:])["candidates"][0]["content"]["parts"][0]["text"]


async def main():
    async with httpx.AsyncClient(timeout=30) as client:
        async for text in stream(client, "What is an async stream?"):
            print(text, end="|", flush=True)
    print()


asyncio.run(main())
