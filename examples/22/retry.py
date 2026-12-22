import asyncio
import random

import httpx

URL = "http://localhost:8765/v1beta/models/practice:generateContent"


async def ask_with_retry(client, prompt, tries=5, base=0.1):
    for attempt in range(tries):
        r = await client.post(URL, json={"contents": [{"parts": [{"text": prompt}]}]}, headers={"x-goog-api-key": "k"})
        if r.status_code not in (429, 500, 503):            # only retry what may work next time
            r.raise_for_status()
            return attempt + 1, r.json()["candidates"][0]["content"]["parts"][0]["text"]
        delay = base * 2 ** attempt                          # exponential backoff: 0.1, 0.2, 0.4 ...
        await asyncio.sleep(delay + random.uniform(0, delay))   # + jitter: clients do not retry in step
    r.raise_for_status()


async def main():
    async with httpx.AsyncClient(timeout=10) as client:
        for prompt in ["Hi there [practice:busy-3]", "Status? [practice:error-500]", "Plain question"]:
            tries, text = await ask_with_retry(client, prompt)
            print(f"tries={tries}: {text}")


asyncio.run(main())
