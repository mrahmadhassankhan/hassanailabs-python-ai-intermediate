import re

import numpy as np

from rag import build_index, embed_many

TESTS = [("Can I refund a course after lesson two?", "digital courses"),       # (question, text the right chunk has)
         ("How many minutes is the account locked?", "15 minutes"),
         ("Do Lahore orders come faster?", "Karachi and Lahore"),
         ("Where is the tracking link?", "track your parcel"),
         ("How long until the refund reaches my bank?", "5 to 7")]
index = build_index("notes")


def words(text):
    """Words of 4+ letters, with a plural s removed: refunds -> refund."""
    return {w.removesuffix("es").removesuffix("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) >= 4}


def vector_scores(question):
    return index["vectors"] @ embed_many([question])[0]


def hybrid_scores(question, weight=0.6):
    asked = words(question)
    keyword = np.array([len(asked & words(c)) / len(asked) for c in index["chunks"]])
    return weight * vector_scores(question) + (1 - weight) * keyword     # meaning and exact words together


for name, score in [("vector", vector_scores), ("hybrid", hybrid_scores)]:
    hits = sum(want in index["chunks"][int(np.argmax(score(q)))] for q, want in TESTS)
    print(f"{name}: hit rate {hits}/{len(TESTS)} = {hits / len(TESTS):.0%}")
