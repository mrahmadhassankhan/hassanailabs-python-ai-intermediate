"""Exercise 36: a terminal client for the notes assistant.   python starter.py What is RAG? --stream
Fill in the five TODOs, then run: python check.py"""
import argparse
import sys

import httpx


def build_parser():
    # TODO 1: prog="notes"; a positional "question" with nargs="*"; --url (default "http://localhost:8000"),
    # --session (default "terminal") and a --stream flag.
    raise NotImplementedError


def format_answer(data):
    # TODO 2: "<answer>\n(sources: a.md, b.md)", or "(sources: none)" when the list is empty.
    raise NotImplementedError


def ask(http, session, question):
    # TODO 3: POST {"session": ..., "question": ...} to /ask, raise for an error status, and return format_answer.
    raise NotImplementedError


def stream(http, session, question, out=sys.stdout):
    # TODO 4: POST the same body to /ask/stream with http.stream(...). Write each piece of r.iter_text() to out as it
    # arrives, then a newline, and return the whole text.
    raise NotImplementedError


def main(argv=None, http=None, out=sys.stdout):
    # TODO 5: parse argv. No question: a message on stderr and return 2. Make an httpx.Client(base_url=args.url)
    # when http is None. Stream or ask, writing to out, and return 0; an httpx.HTTPStatusError returns 1.
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
