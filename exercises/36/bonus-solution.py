"""Bonus 36 (solution, option 3): an eval of the notes assistant's sources, with the fake model from the tests."""
import logging
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "..", "examples", "36")
sys.path[0:0] = [APP, os.path.join(APP, "tests")]

from conftest import FakeModel  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from notes_app import api  # noqa: E402
from notes_app.db import open_db  # noqa: E402
from notes_app.ingest import ingest  # noqa: E402

EVAL = [("Is a dict lookup fast?", "python.md"), ("Can a list change?", "python.md"),
        ("Why use a virtual environment?", "python.md"), ("What is an embedding?", "ai.md"),
        ("How does RAG work?", "ai.md"), ("What does the temperature do?", "ai.md"),
        ("Where does the key live?", "security.md"), ("What is prompt injection?", "security.md")]

logging.getLogger("notes_app").disabled = True
path = os.path.join(tempfile.mkdtemp(), "eval.db")
model = FakeModel()
ingest(open_db(path), model, os.path.join(APP, "notes"))


def eval_db():
    db = open_db(path)
    yield db
    db.close()


api.app.dependency_overrides = {api.get_db: eval_db, api.get_model: lambda: model}
client = TestClient(api.app)
hits = 0
for question, expected in EVAL:
    sources = client.post("/ask", json={"session": "eval", "question": question}).json()["sources"]
    hits += expected in sources
    print(f"{'hit ' if expected in sources else 'MISS'}  {question:35} {sources}")
print(f"hit rate: {hits} of {len(EVAL)}")
