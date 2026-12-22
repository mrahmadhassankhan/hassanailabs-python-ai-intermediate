# Checks exercise 16. Run: python check.py   (checks starter.py)
import csv
import json
import os, sys, tempfile
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
CASES = [{"prompt": "My card was charged twice", "expected": "billing"},
         {"prompt": "میرا آرڈر کہاں ہے؟", "expected": "shipping"},
         {"prompt": "The app crashes", "expected": "bug"}]


@c.test("write_jsonl writes one JSON line per row, makes folders, and keeps Urdu readable")
def _():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "data" / "eval.jsonl"
        same(c.load().write_jsonl(path, CASES), 3, "the number write_jsonl returns")
        lines = path.read_text(encoding="utf-8").splitlines()
        same(len(lines), 3, "the number of lines in the file")
        same("آرڈر" in lines[1], True, "Urdu text written as it is (ensure_ascii=False) on line 2")


@c.test("read_jsonl reads the rows back and skips empty lines")
def _():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "eval.jsonl"
        path.write_text('{"a": 1}\n\n{"a": 2}\n', encoding="utf-8")
        same(c.load().read_jsonl(path), [{"a": 1}, {"a": 2}], "read_jsonl of a file with an empty line")


@c.test("score counts the answers the model got right")
def _():
    m = c.load()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "eval.jsonl"
        path.write_text("".join(json.dumps(x) + "\n" for x in CASES), encoding="utf-8")
        same(m.score(path, lambda p: "billing" if "charged" in p else "bug"), (2, 3), "score with a simple model")


@c.test("find_files searches subfolders and returns sorted relative paths")
def _():
    with tempfile.TemporaryDirectory() as tmp:
        for name in ["b/x.jsonl", "a.jsonl", "b/c/y.jsonl", "notes.txt"]:
            p = Path(tmp) / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("{}\n")
        same(c.load().find_files(tmp, ".jsonl"), ["a.jsonl", "b/c/y.jsonl", "b/x.jsonl"], "find_files(folder, '.jsonl')")


@c.test("save_report writes a CSV with a header and leaves no temp file")
def _():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "report.csv"
        c.load().save_report(path, [{"model": "practice", "score": 2}, {"model": "flash", "score": 3}])
        with open(path, newline="", encoding="utf-8") as f:
            same(list(csv.DictReader(f)), [{"model": "practice", "score": "2"}, {"model": "flash", "score": "3"}],
                 "the rows read back from report.csv")
        same(sorted(p.name for p in Path(tmp).iterdir()), ["report.csv"], "the files left in the folder")


c.done()
