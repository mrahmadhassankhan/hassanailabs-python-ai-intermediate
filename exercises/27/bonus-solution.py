# Bonus 27: cache embeddings in a .npy file, and only embed again when the texts change.
import json
import os
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "practice"))
from embedder import embed  # noqa: E402

from solution import normalise  # noqa: E402


def load_or_embed(texts, embed, path):
    path, names = Path(path), Path(path).with_suffix(".json")
    if path.exists() and names.exists() and json.loads(names.read_text(encoding="utf-8")) == texts:
        print("loaded", path.name)
        return np.load(path)
    vectors = normalise([embed(t) for t in texts]).astype(np.float32)
    np.save(path, vectors)
    names.write_text(json.dumps(texts), encoding="utf-8")
    print("embedded and saved", len(texts), "texts")
    return vectors


faq = ["Refunds within 14 days.", "Delivery in 3 to 5 days.", "Reset your password on the login page."]
load_or_embed(faq, embed, "faq_cache.npy")
print(load_or_embed(faq, embed, "faq_cache.npy").shape)
