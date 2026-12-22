import json

import pytest


@pytest.fixture
def reply():
    """A Gemini reply, as the API sends it. Any test can ask for it by name."""
    return {"candidates": [{"content": {"parts": [{"text": "Hello from the model"}]}}]}


@pytest.fixture(scope="session")
def prices():
    """scope="session": made once for the whole test run, not once per test."""
    return {"gemini-2.5-flash": 0.30, "gemini-2.5-pro": 1.25}


@pytest.fixture
def history(tmp_path):
    path = tmp_path / "history.json"                 # tmp_path: a fresh empty folder for each test
    path.write_text(json.dumps([{"role": "user", "text": "hi"}]))
    yield path                                        # the test runs here
    print("\ncleanup:", path.name)                    # after yield: teardown
