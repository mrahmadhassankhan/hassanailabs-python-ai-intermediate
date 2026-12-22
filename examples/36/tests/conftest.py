import pytest
from fastapi.testclient import TestClient

from notes_app import api
from notes_app.db import open_db
from notes_app.ingest import ingest

WORDS = ["list", "dict", "virtual", "embedding", "rag", "temperature", "key", "injection"]   # one in every note


class FakeModel:
    """Answers like the real ModelClient, with no network: vectors from keywords, and a fixed answer."""
    def __init__(self, fail=False):
        self.calls, self.fail = 0, fail

    def embed(self, texts):
        import numpy as np
        rows = [[1.0 if w in t.lower() else 0.0 for w in WORDS] for t in texts]
        v = np.array([r + [0.0 if any(r) else 1.0] for r in rows], dtype=np.float32)   # last: "about nothing"
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    def generate(self, contents, system):
        self.calls += 1
        if self.fail:
            import httpx
            raise httpx.HTTPStatusError("500", request=httpx.Request("POST", "http://model"),
                                        response=httpx.Response(500))
        return "From your notes: [1]"

    def stream(self, contents, system):
        self.calls += 1
        yield from ["From your ", "notes: [1]"]


@pytest.fixture
def model():
    return FakeModel()


@pytest.fixture
def client(tmp_path, model):
    path = tmp_path / "test.db"
    ingest(open_db(path), model, "notes")

    def test_db():
        db = open_db(path)
        yield db
        db.close()
    api.app.dependency_overrides = {api.get_db: test_db, api.get_model: lambda: model}
    yield TestClient(api.app)
    api.app.dependency_overrides = {}
