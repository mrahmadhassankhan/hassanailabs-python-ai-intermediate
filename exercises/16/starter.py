# Exercise 16: an evaluation set on disk (review of lessons 13 to 16)
# Replace each "raise NotImplementedError". Run: python check.py
import csv
import json
import os
import tempfile
from pathlib import Path


def write_jsonl(path, rows):
    """Write each dict in rows as one JSON line (ensure_ascii=False, encoding="utf-8"). Make the parent folders if
    they are missing. Return the number of lines written."""
    raise NotImplementedError


def read_jsonl(path):
    """Return the list of dicts in a JSON Lines file. Skip empty lines."""
    raise NotImplementedError


def score(path, model):
    """Run model(prompt) for every case in the JSONL file (keys "prompt" and "expected").
    Return (number correct, number of cases)."""
    raise NotImplementedError


def find_files(folder, suffix):
    """Every file under folder (in subfolders too) whose suffix is `suffix` (for example ".jsonl"),
    as sorted paths relative to folder, written with "/" (use .relative_to(folder).as_posix())."""
    raise NotImplementedError


def save_report(path, rows):
    """Write rows (dicts with the same keys) as CSV with a header, safely: write a temp file in the same folder
    with tempfile.mkstemp, then os.replace it onto path."""
    raise NotImplementedError
