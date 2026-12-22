# Checks exercise 35. Run: python check.py   (checks starter.py)
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
ITEMS = [("python.md", "A dict maps keys to values."), ("ai.md", "RAG puts your notes in the prompt."),
         ("security.md", "Keep the key on the server.")]
VECTORS = [[1, 0, 0], [0, 1, 0], [0, 0.6, 0.8]]


def filled():
    m = c.load()
    db = m.open_db()
    m.store_chunks(db, ITEMS, VECTORS)
    return m, db


@c.test("to_blob and from_blob keep the numbers")
def _():
    m = c.load()
    blob = m.to_blob([0.5, -1, 2])
    same((type(blob).__name__, len(blob)), ("bytes", 12), "(type, length) of to_blob([0.5, -1, 2])")
    same(m.from_blob(blob).tolist(), [0.5, -1.0, 2.0], "from_blob(to_blob(...))")


@c.test("store_chunks adds new chunks and skips stored ones")
def _():
    m, db = filled()
    same(m.store_chunks(db, ITEMS[:1] + [("x.md", "A new note.")], [[1, 0, 0], [0, 0, 1]]), 1, "the count when one of two is new")
    same(db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0], 4, "the rows in chunks")


@c.test("search returns the best chunks above the threshold")
def _():
    m, db = filled()
    same(m.search(db, [0, 1, 0.2]), [("ai.md", "RAG puts your notes in the prompt.", 0.98),
                                     ("security.md", "Keep the key on the server.", 0.75)], "search(db, [0, 1, 0.2])")
    same(m.search(db, [-1, -1, -1]), [], "search for a vector that matches nothing")
    same(m.search(m.open_db(), [1, 0, 0]), [], "search in an empty database")


@c.test("save_turn and last_turns keep the conversation")
def _():
    m, db = filled()
    m.save_turn(db, "ali", "Q1", "A1")
    m.save_turn(db, "sara", "Other", "Other answer")
    m.save_turn(db, "ali", "Q2", "A2")
    same(m.last_turns(db, "ali", n=3), [("model", "A1"), ("user", "Q2"), ("model", "A2")], 'last_turns(db, "ali", n=3)')


@c.test("answer_question retrieves, asks with history, and saves the turn")
def _():
    m, db = filled()
    seen = []

    def generate(contents):
        seen.append(contents)
        return "From the notes: [1]"
    embed = lambda q: [0, 1, 0] if "RAG" in q else [-1, -1, -1]
    same(m.answer_question(db, embed, generate, "ali", "What is RAG?"), ("From the notes: [1]", ["ai.md", "security.md"]), "the answer and sources")
    same(seen[0][-1]["parts"][0]["text"], "Context:\n[1] RAG puts your notes in the prompt.\n[2] Keep the key on the server.\n\nQuestion: What is RAG?", "the prompt")
    same(m.answer_question(db, embed, generate, "ali", "Capital of France?"), (m.NO_ANSWER, []), "a question the notes do not cover")
    same(len(seen), 1, "the number of model calls (none for the second question)")
    m.answer_question(db, embed, generate, "ali", "And RAG again?")
    same([x["role"] for x in seen[1]], ["user", "model", "user", "model", "user"], "the roles sent with the third question")


c.done()
