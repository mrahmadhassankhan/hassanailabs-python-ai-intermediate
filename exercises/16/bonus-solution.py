# Bonus 16: compare two prompt versions on one evaluation set, with gzip-compressed JSON Lines.
import gzip
import json
from pathlib import Path


def save(path, rows):
    with gzip.open(path, "wt", encoding="utf-8") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return {r["id"]: r for r in map(json.loads, f)}


def compare(a, b):
    old, new = load(a), load(b)
    print(f"v1: {sum(r['ok'] for r in old.values())} of {len(old)}   v2: {sum(r['ok'] for r in new.values())} of {len(new)}")
    worse = [i for i in old if old[i]["ok"] and not new[i]["ok"]]
    print("regressions:", worse or "none")


if __name__ == "__main__":
    save("results-v1.jsonl.gz", [{"id": 1, "ok": True}, {"id": 2, "ok": False}, {"id": 3, "ok": True}])
    save("results-v2.jsonl.gz", [{"id": 1, "ok": True}, {"id": 2, "ok": True}, {"id": 3, "ok": False}])
    compare("results-v1.jsonl.gz", "results-v2.jsonl.gz")
    for p in Path(".").glob("results-v*.jsonl.gz"):
        p.unlink()
