"""Exercise 29 (solution): a label command.   python solution.py My parcel is late --labels billing shipping"""
import argparse
import json
import os
import sys

import httpx

MODELS = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro"]


def temperature(text):
    value = float(text)                                  # "hot" -> ValueError -> argparse: invalid value
    if not 0 <= value <= 2:
        raise argparse.ArgumentTypeError(f"{value} is not between 0 and 2")
    return value


def build_parser():
    parser = argparse.ArgumentParser(prog="label", description="Label a text with a model.")
    parser.add_argument("text", nargs="*", help="the text; read from stdin when left out")
    parser.add_argument("-l", "--labels", nargs="+", default=["billing", "shipping", "account"])
    parser.add_argument("-m", "--model", choices=MODELS, default=MODELS[0])
    parser.add_argument("-t", "--temperature", type=temperature, default=0.0)
    parser.add_argument("--json", action="store_true", help="print one line of JSON")
    return parser


def read_text(words, stdin):
    return " ".join(words).strip() or stdin.read().strip()


def build_prompt(text, labels):
    return f"Labels: {', '.join(labels)}\nMessage: {text}\nAnswer with one label."


def main(argv=None, stdin=sys.stdin, stdout=sys.stdout):
    args = build_parser().parse_args(argv)
    text = read_text(args.text, stdin)
    if not text:
        print("label: no text given", file=sys.stderr)
        return 2
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    body = {"contents": [{"parts": [{"text": build_prompt(text, args.labels)}]}],
            "generationConfig": {"temperature": args.temperature}}
    try:
        r = httpx.post(f"{base}/v1beta/models/{args.model}:generateContent", json=body,
                       headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}, timeout=30)
        r.raise_for_status()
    except httpx.HTTPError as e:
        print(f"label: the call failed: {e}", file=sys.stderr)
        return 1
    answer = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    label = answer.removeprefix("Label: ").strip().lower()
    print(json.dumps({"text": text, "label": label}) if args.json else label, file=stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
