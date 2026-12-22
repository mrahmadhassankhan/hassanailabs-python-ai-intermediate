"""One command, two subcommands:  python ai.py ask "Hi"   |   python ai.py tokens notes.txt"""
import argparse
import os
import sys

import httpx

from ask import MODELS, ask, get_key


def count_tokens(text, model, key):
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    r = httpx.post(f"{base}/v1beta/models/{model}:countTokens", json={"contents": [{"parts": [{"text": text}]}]},
                   headers={"x-goog-api-key": key}, timeout=30)
    r.raise_for_status()
    return r.json()["totalTokens"]


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ai", description="Small AI tools.")
    parser.add_argument("-m", "--model", choices=MODELS, default=MODELS[0], metavar="MODEL")
    sub = parser.add_subparsers(dest="command", required=True)

    p_ask = sub.add_parser("ask", help="ask one question")
    p_ask.add_argument("prompt", nargs="+")

    p_tok = sub.add_parser("tokens", help="count the tokens of files")
    p_tok.add_argument("files", nargs="+", type=argparse.FileType("r", encoding="utf-8"))

    args = parser.parse_args(argv)
    key = get_key() or ""
    if args.command == "ask":
        print(ask(" ".join(args.prompt), args.model, 0.7, key)[0])
    else:
        for f in args.files:
            print(f"{f.name}: {count_tokens(f.read(), args.model, key)} tokens")
    return 0


if __name__ == "__main__":
    sys.exit(main())
