import asyncio
import time

import httpx

URL = "http://localhost:8765/v1beta/models/practice:generateContent"
running = most = 0


async def ask(client, limit, i):
    global running, most
    async with limit:                                       # at most 4 inside this block at the same time
        running += 1
        most = max(most, running)
        body = {"contents": [{"parts": [{"text": f"Prompt {i} [practice:slow-0.3]"}]}]}
        r = await client.post(URL, json=body, headers={"x-goog-api-key": "k"})
        running -= 1
        return r.status_code


async def main():
    limit = asyncio.Semaphore(4)
    async with httpx.AsyncClient(timeout=10) as client:     # one async client for every call
        start = time.perf_counter()
        codes = await asyncio.gather(*(ask(client, limit, i) for i in range(20)))
    print(f"{len(codes)} calls, all 200: {set(codes) == {200}}, at most {most} at once, {time.perf_counter() - start:.1f} s")


asyncio.run(main())
