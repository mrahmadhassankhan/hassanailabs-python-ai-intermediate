import gzip
import json
from pathlib import Path

EVAL = [{"id": 1, "prompt": "My card was charged twice", "expected": "billing"},
        {"id": 2, "prompt": "The app crashes on start", "expected": "bug"},
        {"id": 3, "prompt": "Can I get a refund?", "expected": "billing"},
        {"id": 4, "prompt": "Where is my order?", "expected": "shipping"}]


def model(prompt):                                     # a stand-in model with simple rules
    words = prompt.lower()
    return "billing" if "charged" in words or "refund" in words else "bug" if "crash" in words else "other"


path = Path("data/eval.jsonl")
path.parent.mkdir(exist_ok=True)
with path.open("w", encoding="utf-8") as f:            # JSON Lines: one JSON object per line
    for case in EVAL:
        f.write(json.dumps(case, ensure_ascii=False) + "\n")
print(path.read_text(encoding="utf-8").splitlines()[0])

results = []
with path.open(encoding="utf-8") as f:
    for line in f:                                     # read one line at a time: works for millions of rows
        case = json.loads(line)
        got = model(case["prompt"])
        results.append({**case, "got": got, "ok": got == case["expected"]})
print(f"score: {sum(r['ok'] for r in results)} of {len(results)}")
for r in results:
    if not r["ok"]:
        print("wrong:", r["prompt"], "->", r["got"], "expected", r["expected"])

with gzip.open("data/results.jsonl.gz", "wt", encoding="utf-8") as f:
    f.writelines(json.dumps(r) + "\n" for r in results)
print(sorted(p.name for p in path.parent.iterdir()))
