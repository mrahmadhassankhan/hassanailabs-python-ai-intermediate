# Bonus 28: hit rate at k=1 and k=2, then hybrid scores.
import os
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "practice"))
from embedder import embed  # noqa: E402

from solution import build_index, retrieve  # noqa: E402

docs = {p.name: p.read_text(encoding="utf-8") for p in sorted((ROOT / "examples" / "28" / "notes").glob("*.md"))}
index = build_index(docs, embed)
TESTS = [("Can I refund a course after lesson two?", "digital courses"),
         ("How many minutes is the account locked?", "15 minutes"),
         ("Do Lahore orders come faster?", "Karachi and Lahore"),
         ("Where is the tracking link?", "track your parcel"),
         ("How long until the refund reaches my bank?", "5 to 7")]

for k in (1, 2):
    hits = sum(any(want in chunk for chunk, _ in retrieve(index, q, embed, k=k, threshold=0)) for q, want in TESTS)
    print(f"vector, k={k}: {hits}/{len(TESTS)}")


def words(text):
    return {w.removesuffix("es").removesuffix("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) >= 4}


def hybrid_best(question):
    q = np.asarray(embed(question))
    vector = index["vectors"] @ (q / np.linalg.norm(q))
    keyword = np.array([len(words(question) & words(c)) / max(len(words(question)), 1) for c in index["chunks"]])
    return index["chunks"][int(np.argmax(0.6 * vector + 0.4 * keyword))]


print(f"hybrid, k=1: {sum(want in hybrid_best(q) for q, want in TESTS)}/{len(TESTS)}")
