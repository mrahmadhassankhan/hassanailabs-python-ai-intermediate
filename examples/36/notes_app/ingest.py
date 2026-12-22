"""Ingest notes:  python -m notes_app.ingest notes"""
import sys
from pathlib import Path

import numpy as np

from .config import settings
from .db import open_db
from .model import ModelClient


def chunks_of(folder):
    for path in sorted(Path(folder).glob("*.md")):
        for paragraph in path.read_text(encoding="utf-8").split("\n\n"):
            if paragraph.strip() and not paragraph.startswith("#"):
                yield path.name, paragraph.strip()


def ingest(db, model, folder):
    known = {row[0] for row in db.execute("SELECT text FROM chunks")}
    new = [(source, text) for source, text in chunks_of(folder) if text not in known]
    if new:
        vectors = model.embed([text for _, text in new])            # one call for every new chunk
        db.executemany("INSERT INTO chunks (source, text, vector) VALUES (?, ?, ?)",
                       [(s, t, v.astype(np.float32).tobytes()) for (s, t), v in zip(new, vectors)])
        db.commit()
    return len(new)


if __name__ == "__main__":
    db = open_db(settings.db_path)
    added = ingest(db, ModelClient(), sys.argv[1] if len(sys.argv) > 1 else "notes")
    total = db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    print(f"added {added} chunks; {total} in {settings.db_path}")
