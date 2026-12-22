"""Bonus 35 (solution): re-ingest only the notes that changed, using a fingerprint of each file."""
import hashlib
import sqlite3
from pathlib import Path


def ingest_changed(db, folder, embed):
    db.execute("CREATE TABLE IF NOT EXISTS files (source TEXT PRIMARY KEY, fingerprint TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS chunks (id INTEGER PRIMARY KEY, source TEXT, text TEXT, vector BLOB)")
    counts = {"new": 0, "changed": 0, "unchanged": 0}
    for path in sorted(Path(folder).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        fp = hashlib.sha256(text.encode()).hexdigest()
        row = db.execute("SELECT fingerprint FROM files WHERE source = ?", (path.name,)).fetchone()
        if row and row[0] == fp:
            counts["unchanged"] += 1
            continue
        counts["changed" if row else "new"] += 1
        db.execute("DELETE FROM chunks WHERE source = ?", (path.name,))
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip() and not p.startswith("#")]
        db.executemany("INSERT INTO chunks (source, text, vector) VALUES (?, ?, ?)",
                       [(path.name, p, embed(p)) for p in paragraphs])
        db.execute("INSERT OR REPLACE INTO files VALUES (?, ?)", (path.name, fp))
    db.commit()
    return counts


if __name__ == "__main__":
    import shutil
    import tempfile
    fake_embed = lambda text: hashlib.sha256(text.encode()).digest()       # stands in for the model, for this demo
    with tempfile.TemporaryDirectory() as d:
        shutil.copytree("../../examples/35/notes", d, dirs_exist_ok=True)
        db = sqlite3.connect(":memory:")
        print(ingest_changed(db, d, fake_embed))
        (Path(d) / "ai.md").write_text("# AI\n\nA token is a piece of a word.\n", encoding="utf-8")
        print(ingest_changed(db, d, fake_embed))
        print(db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0], "chunks")
