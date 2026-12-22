"""Exercise 35 (solution): the core of the notes assistant, in one file."""
import sqlite3

import numpy as np

SCHEMA = """
CREATE TABLE IF NOT EXISTS chunks (id INTEGER PRIMARY KEY, source TEXT, text TEXT UNIQUE, vector BLOB);
CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, session TEXT, role TEXT, text TEXT);
"""
NO_ANSWER = "I don't know: your notes do not cover that."


def open_db(path=":memory:"):
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    return db


def to_blob(vector):
    return np.asarray(vector, dtype=np.float32).tobytes()


def from_blob(blob):
    return np.frombuffer(blob, dtype=np.float32)


def store_chunks(db, items, vectors):
    before = db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    db.executemany("INSERT OR IGNORE INTO chunks (source, text, vector) VALUES (?, ?, ?)",
                   [(source, text, to_blob(v)) for (source, text), v in zip(items, vectors)])
    db.commit()
    return db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0] - before


def search(db, query_vector, k=2, threshold=0.5):
    rows = db.execute("SELECT source, text, vector FROM chunks ORDER BY id").fetchall()
    if not rows:
        return []
    matrix = np.array([from_blob(v) for _, _, v in rows])
    q = np.asarray(query_vector, dtype=np.float32)
    scores = matrix @ q / (np.linalg.norm(matrix, axis=1) * np.linalg.norm(q))
    best = [i for i in np.argsort(scores)[::-1][:k] if scores[i] >= threshold]
    return [(rows[i][0], rows[i][1], round(float(scores[i]), 2)) for i in best]


def save_turn(db, session, question, answer):
    db.executemany("INSERT INTO messages (session, role, text) VALUES (?, ?, ?)",
                   [(session, "user", question), (session, "model", answer)])
    db.commit()


def last_turns(db, session, n=4):
    rows = db.execute("SELECT role, text FROM messages WHERE session = ? ORDER BY id DESC LIMIT ?", (session, n))
    return list(reversed(rows.fetchall()))


def answer_question(db, embed, generate, session, question):
    found = search(db, embed(question))
    if not found:
        answer = NO_ANSWER
    else:
        context = "\n".join(f"[{n}] {text}" for n, (_, text, _) in enumerate(found, 1))
        turns = [{"role": role, "parts": [{"text": text}]} for role, text in last_turns(db, session)]
        answer = generate(turns + [{"role": "user", "parts": [{"text": f"Context:\n{context}\n\nQuestion: {question}"}]}])
    save_turn(db, session, question, answer)
    return answer, sorted({source for source, _, _ in found})
