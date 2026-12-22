# Exercise 24: the heart of a batch prompt runner (review of lessons 21 to 24)
# A solution. Run: python check.py solution.py
import asyncio
import json
import time

import httpx


def load_prompts(text):
    """JSON Lines -> list of dicts, checked."""
    items = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        row = json.loads(line)
        if "id" not in row or "prompt" not in row:
            raise ValueError(f"line {number}: every row needs an id and a prompt")
        items.append(row)
    return items


async def run_one(client, gate, item, tries=3):
    """One prompt, with retries, timed."""
    async with gate:
        start = time.perf_counter()
        answer, error = None, None
        for attempt in range(tries):
            r = await client.post("/models/practice:generateContent",
                                  json={"contents": [{"parts": [{"text": item["prompt"]}]}]})
            if r.status_code in (429, 500, 503) and attempt < tries - 1:
                await asyncio.sleep(0.01 * 2 ** attempt)
                continue
            try:
                r.raise_for_status()
                answer = r.json()["candidates"][0]["content"]["parts"][0]["text"]
            except httpx.HTTPStatusError as e:
                error = type(e).__name__
            break
        return {"id": item["id"], "answer": answer, "error": error, "ms": round((time.perf_counter() - start) * 1000)}


async def run_batch(client, items, concurrency):
    """All items, a shared limit, results in order."""
    gate = asyncio.Semaphore(concurrency)
    return await asyncio.gather(*(run_one(client, gate, item) for item in items))


def summarise(results):
    """Counts and the mean time."""
    done = [r for r in results if r["answer"] is not None]
    return {"prompts": len(results), "answered": len(done), "failed": len(results) - len(done),
            "mean_ms": round(sum(r["ms"] for r in done) / len(done)) if done else 0}


def join_stream(lines):
    """The whole streamed text."""
    pieces = []
    for line in lines:
        if line.startswith("data: "):
            chunk = json.loads(line[6:])
            pieces.append(chunk["candidates"][0]["content"]["parts"][0]["text"])
    return "".join(pieces)
