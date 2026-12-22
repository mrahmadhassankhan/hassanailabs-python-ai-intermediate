"""A terminal client for the notes assistant.   python client.py "What is RAG?" --stream"""
import argparse
import sys

import httpx


def main(argv=None):
    parser = argparse.ArgumentParser(prog="notes", description="Ask the notes assistant.")
    parser.add_argument("question", nargs="*", help="the question; with none, ask several in a row")
    parser.add_argument("--url", default="http://localhost:8000")
    parser.add_argument("--session", default="terminal")
    parser.add_argument("--stream", action="store_true", help="print the answer as it arrives")
    args = parser.parse_args(argv)

    with httpx.Client(base_url=args.url, timeout=60) as http:
        questions = [" ".join(args.question)] if args.question else iter(lambda: input("you> ").strip(), "")
        try:
            for q in questions:
                body = {"session": args.session, "question": q}
                if args.stream:
                    with http.stream("POST", "/ask/stream", json=body) as r:
                        r.raise_for_status()
                        for piece in r.iter_text():
                            print(piece, end="", flush=True)
                    print()
                else:
                    r = http.post("/ask", json=body)
                    r.raise_for_status()
                    data = r.json()
                    print(f"{data['answer']}\n(sources: {', '.join(data['sources']) or 'none'})")
        except httpx.HTTPStatusError as e:
            print(f"notes: the server answered {e.response.status_code}", file=sys.stderr)
            return 1
        except httpx.ConnectError:
            print(f"notes: no server at {args.url}; start it with uvicorn notes_app.api:app", file=sys.stderr)
            return 1
        except (EOFError, KeyboardInterrupt):
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
