"""ask: send a prompt to a model from the terminal.

    python ask.py What is RAG?
    echo "Summarise: ..." | python ask.py --model gemini-2.5-pro
"""
import argparse
import getpass
import os
import sys

import httpx

MODELS = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro"]


def build_parser():
    parser = argparse.ArgumentParser(prog="ask", description="Send a prompt to a model and print the answer.")
    parser.add_argument("prompt", nargs="*", help="the prompt; read from stdin when left out")
    parser.add_argument("-m", "--model", choices=MODELS, default=MODELS[0], metavar="MODEL",
                        help="one of %(choices)s (default: %(default)s)")
    parser.add_argument("-t", "--temperature", type=float, default=0.7, help="0 to 2 (default: %(default)s)")
    parser.add_argument("--tokens", action="store_true", help="also print the tokens used")
    return parser


def get_key():
    key = os.getenv("GEMINI_API_KEY")
    if not key and sys.stdin.isatty():
        key = getpass.getpass("API key (not shown): ")
    return key


def ask(prompt, model, temperature, key):
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": temperature}}
    r = httpx.post(f"{base}/v1beta/models/{model}:generateContent", json=body,
                   headers={"x-goog-api-key": key}, timeout=60)
    r.raise_for_status()
    data = r.json()
    return data["candidates"][0]["content"]["parts"][0]["text"], data["usageMetadata"]["totalTokenCount"]


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not 0 <= args.temperature <= 2:
        parser.error(f"argument -t/--temperature: {args.temperature} is not between 0 and 2")
    prompt = " ".join(args.prompt) or sys.stdin.read().strip()
    if not prompt:
        parser.error("no prompt: give one, or pipe text in")
    key = get_key()
    if not key:
        print("ask: set GEMINI_API_KEY first", file=sys.stderr)
        return 1
    try:
        text, tokens = ask(prompt, args.model, args.temperature, key)
    except httpx.HTTPError as e:
        print(f"ask: the call failed: {e}", file=sys.stderr)
        return 1
    print(text)
    if args.tokens:
        print(f"[{args.model}, {tokens} tokens]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
