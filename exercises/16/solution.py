# Exercise 16: an evaluation set on disk (review of lessons 13 to 16)
# A solution. Run: python check.py solution.py
import csv
import json
import os
import tempfile
from pathlib import Path


def write_jsonl(path, rows):
    """One JSON object per line."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(rows)


def read_jsonl(path):
    """The dicts, skipping empty lines."""
    with Path(path).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def score(path, model):
    """(correct, total)"""
    cases = read_jsonl(path)
    correct = sum(model(case["prompt"]) == case["expected"] for case in cases)
    return correct, len(cases)


def find_files(folder, suffix):
    """Sorted relative paths of every file with this suffix."""
    folder = Path(folder)
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and p.suffix == suffix)


def save_report(path, rows):
    """CSV, written to a temp file first, then swapped in."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    os.replace(tmp, path)
