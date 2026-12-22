"""Batch prompt runner: python runner.py prompts.jsonl --concurrency 4 --output results.jsonl"""
import argparse
import asyncio
import json
import logging
import os
import random
import time
from pathlib import Path

import httpx

log = logging.getLogger("runner")
RETRY = {429, 500, 503}


def load(path):
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    for row in rows:
        if "id" not in row or "prompt" not in row:
            raise ValueError(f"every line needs an id and a prompt: {row}")
    return rows


async def ask(client, model, prompt, tries):
    body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0}}
    for attempt in range(tries):
        r = await client.post(f"/models/{model}:generateContent", json=body)
        if r.status_code in RETRY and attempt < tries - 1:
            log.info("retry %d after %d", attempt + 1, r.status_code)
            await asyncio.sleep(0.1 * 2 ** attempt + random.uniform(0, 0.05))
            continue
        r.raise_for_status()
        data = r.json()
        return data["candidates"][0]["content"]["parts"][0]["text"], data["usageMetadata"]["totalTokenCount"]


async def run_one(client, gate, args, row):
    async with gate:                                         # at most --concurrency calls at once
        start = time.perf_counter()
        result = {"id": row["id"], "prompt": row["prompt"]}
        try:
            async with asyncio.timeout(args.timeout):
                answer, tokens = await ask(client, args.model, row["prompt"], args.tries)
            label = answer.removeprefix("Label: ").strip().lower()
            result.update(answer=label, tokens=tokens, ok=label == row.get("expected", label))
        except (httpx.HTTPError, TimeoutError) as e:
            result.update(answer=None, tokens=0, ok=False, error=type(e).__name__)
        result["ms"] = round((time.perf_counter() - start) * 1000)
        log.info("%s done in %d ms", row["id"], result["ms"])
        return result


async def run(args):
    rows = load(args.input)
    gate = asyncio.Semaphore(args.concurrency)
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    headers = {"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}
    async with httpx.AsyncClient(base_url=f"{base}/v1beta", headers=headers, timeout=60) as client:
        results = await asyncio.gather(*(run_one(client, gate, args, row) for row in rows))
    with open(args.output, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in results)
    return results


def summary(results):
    done = [r for r in results if r["answer"] is not None]
    return {"prompts": len(results), "answered": len(done), "correct": sum(r["ok"] for r in results),
            "tokens": sum(r["tokens"] for r in results),
            "mean_ms": round(sum(r["ms"] for r in done) / len(done)) if done else 0}


def main():
    parser = argparse.ArgumentParser(description="Run every prompt of a JSONL file against a model.")
    parser.add_argument("input")
    parser.add_argument("--output", default="results.jsonl")
    parser.add_argument("--model", default=os.getenv("AI_MODEL", "gemini-2.5-flash"))
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--tries", type=int, default=4)
    parser.add_argument("--timeout", type=float, default=30)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)             # hide httpx's own line per request
    start = time.perf_counter()
    results = asyncio.run(run(args))
    print(json.dumps(summary(results)), f"in {time.perf_counter() - start:.1f} s")


if __name__ == "__main__":
    main()
