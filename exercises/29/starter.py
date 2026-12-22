"""Exercise 29: a label command.   python starter.py My parcel is late --labels billing shipping
Fill in the five TODOs, then run: python check.py"""
import argparse
import json
import os
import sys

import httpx

MODELS = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro"]


def temperature(text):
    # TODO 1: an argparse type. Turn text into a float; raise argparse.ArgumentTypeError when it is not 0 to 2.
    raise NotImplementedError


def build_parser():
    # TODO 2: prog="label". A positional "text" with nargs="*"; -l/--labels with nargs="+" and the default
    # ["billing", "shipping", "account"]; -m/--model with choices=MODELS; -t/--temperature with type=temperature
    # and default 0.0; --json with action="store_true".
    raise NotImplementedError


def read_text(words, stdin):
    # TODO 3: the words joined with spaces, or, when there are none, everything read from stdin. Strip both.
    raise NotImplementedError


def build_prompt(text, labels):
    # TODO 4: "Labels: a, b\nMessage: <text>\nAnswer with one label."
    raise NotImplementedError


def main(argv=None, stdin=sys.stdin, stdout=sys.stdout):
    # TODO 5: parse argv; read the text (no text: print to stderr and return 2); POST the prompt to
    # {AI_BASE_URL}/v1beta/models/{model}:generateContent with the temperature and the key from GEMINI_API_KEY.
    # An httpx.HTTPError: print to stderr, return 1. Otherwise print the label (lower case, without "Label: "),
    # or with --json the line {"text": ..., "label": ...}, to stdout, and return 0.
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
