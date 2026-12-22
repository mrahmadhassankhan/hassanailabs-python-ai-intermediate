"""Exercise 35: the core of the notes assistant, in one file.  Fill in the five TODOs, then run: python check.py"""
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
    # TODO 1: the vector as float32 bytes, for a BLOB column (np.asarray(..., dtype=np.float32).tobytes()).
    raise NotImplementedError


def from_blob(blob):
    # TODO 1 (cont.): the bytes back to a float32 NumPy array (np.frombuffer).
    raise NotImplementedError


def store_chunks(db, items, vectors):
    # TODO 2: items are (source, text) pairs, one vector each. INSERT OR IGNORE them (text is UNIQUE, so a chunk that
    # is already stored is skipped), commit, and return how many rows were really added.
    raise NotImplementedError


def search(db, query_vector, k=2, threshold=0.5):
    # TODO 3: read every chunk, score each by cosine with query_vector, and return up to k (source, text, score)
    # tuples, best first, with the score rounded to 2 places. Leave out scores below threshold. No chunks: [].
    raise NotImplementedError


def save_turn(db, session, question, answer):
    # TODO 4: two rows in messages: (session, "user", question) and (session, "model", answer). Commit.
    raise NotImplementedError


def last_turns(db, session, n=4):
    # TODO 4 (cont.): the last n (role, text) rows of this session, oldest first.
    raise NotImplementedError


def answer_question(db, embed, generate, session, question):
    # TODO 5: search with embed(question). Nothing found: the answer is NO_ANSWER and generate is never called.
    # Otherwise number the chunks under "Context:", add "Question: ...", put the last turns before it as contents
    # ({"role": ..., "parts": [{"text": ...}]}), and call generate(contents). Save the turn, and return
    # (answer, the sorted list of different sources).
    raise NotImplementedError
