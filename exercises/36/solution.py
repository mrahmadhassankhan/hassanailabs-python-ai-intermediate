"""Exercise 36 (solution): a terminal client for the notes assistant.   python solution.py What is RAG? --stream"""
import argparse
import sys

import httpx


def build_parser():
    parser = argparse.ArgumentParser(prog="notes", description="Ask the notes assistant.")
    parser.add_argument("question", nargs="*")
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--session", default="terminal")
    parser.add_argument("--stream", action="store_true")
    return parser


def format_answer(data):
    return f"{data['answer']}\n(sources: {', '.join(data['sources']) or 'none'})"


def ask(http, session, question):
    r = http.post("/ask", json={"session": session, "question": question})
    r.raise_for_status()
    return format_answer(r.json())


def stream(http, session, question, out=sys.stdout):
    parts = []
    with http.stream("POST", "/ask/stream", json={"session": session, "question": question}) as r:
        r.raise_for_status()
        for piece in r.iter_text():
            out.write(piece)
            parts.append(piece)
    out.write("\n")
    return "".join(parts)


def main(argv=None, http=None, out=sys.stdout):
    args = build_parser().parse_args(argv)
    if not args.question:
        print("notes: give a question", file=sys.stderr)
        return 2
    question = " ".join(args.question)
    http = http or httpx.Client(base_url=args.url, timeout=60)
    try:
        if args.stream:
            stream(http, args.session, question, out)
        else:
            out.write(ask(http, args.session, question) + "\n")
    except httpx.HTTPStatusError as e:
        print(f"notes: the server answered {e.response.status_code}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
