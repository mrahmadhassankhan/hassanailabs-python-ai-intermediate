# Bonus 24: re-run only the prompts that failed last time. Start the practice server first.
#   python bonus-solution.py
import asyncio
import json

import httpx

from solution import run_batch, summarise

previous = [{"id": "1", "prompt": "What is A?", "answer": "an old answer", "error": None, "ms": 10},
            {"id": "2", "prompt": "What is B?", "answer": None, "error": "HTTPStatusError", "ms": 3}]


async def main():
    failed = [r for r in previous if r["answer"] is None]
    async with httpx.AsyncClient(base_url="http://localhost:8765/v1beta", headers={"x-goog-api-key": "k"}) as client:
        fresh = {r["id"]: r for r in await run_batch(client, failed, 4)}
    merged = [fresh.get(r["id"], r) for r in previous]
    print(f"re-ran {len(failed)}, still failing {sum(r['answer'] is None for r in fresh.values())}")
    print(json.dumps(summarise(merged)))


asyncio.run(main())
