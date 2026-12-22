"""Bonus 29: python bonus-solution.py one My parcel is late   |   python bonus-solution.py file tickets.txt"""
import argparse
import os
import sys
from collections import Counter

import httpx

from solution import MODELS, build_prompt, temperature


def label(client, model, temp, text, labels):
    body = {"contents": [{"parts": [{"text": build_prompt(text, labels)}]}], "generationConfig": {"temperature": temp}}
    r = client.post(f"/v1beta/models/{model}:generateContent", json=body)
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"].removeprefix("Label: ").strip().lower()


def main(argv=None):
    parser = argparse.ArgumentParser(prog="label")
    parser.add_argument("-l", "--labels", nargs="+", default=["billing", "shipping", "account"])
    parser.add_argument("-m", "--model", choices=MODELS, default=MODELS[0])
    parser.add_argument("-t", "--temperature", type=temperature, default=0.0)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("one").add_argument("text", nargs="+")
    sub.add_parser("file").add_argument("path", type=argparse.FileType("r", encoding="utf-8"))
    args = parser.parse_args(argv)

    lines = [" ".join(args.text)] if args.command == "one" else [x.strip() for x in args.path if x.strip()]
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    counts, failed = Counter(), 0
    with httpx.Client(base_url=base, headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}, timeout=30) as client:
        for line in lines:
            try:
                got = label(client, args.model, args.temperature, line, args.labels)
            except httpx.HTTPError as e:
                print(f"label: {line!r} failed: {e}", file=sys.stderr)
                failed += 1
                continue
            counts[got] += 1
            print(f"{got}\t{line}")
    print(dict(counts), file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
