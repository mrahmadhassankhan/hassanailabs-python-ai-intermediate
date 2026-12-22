# Bonus 22: 4 workers and a queue. Start the practice server first: python practice/practice_ai.py
import asyncio
from collections import Counter

import httpx

from solution import ask_with_retry


async def worker(name, client, queue, answers, done_by):
    while True:
        i, prompt = await queue.get()
        try:
            answers[i] = await ask_with_retry(client, prompt)
            done_by[name] += 1
        finally:
            queue.task_done()


async def main():
    prompts = [f"Question {i} [practice:slow-0.1]" for i in range(20)]
    queue, answers, done_by = asyncio.Queue(), [None] * len(prompts), Counter()
    for item in enumerate(prompts):
        queue.put_nowait(item)
    async with httpx.AsyncClient(base_url="http://localhost:8765/v1beta", headers={"x-goog-api-key": "k"}) as client:
        workers = [asyncio.create_task(worker(f"w{n}", client, queue, answers, done_by)) for n in range(4)]
        await queue.join()
        for w in workers:
            w.cancel()
    print(sum(a is not None for a in answers), "answers;", dict(sorted(done_by.items())))


asyncio.run(main())
