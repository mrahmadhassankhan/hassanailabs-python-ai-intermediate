# Exercise 15: write the tests for an AI client, without a key and without the internet.
# client.py is already written. Your job: finish the five TODOs below (one fixture, four tests).
# Run: python check.py   (it runs your tests against client.py, then against four broken clients)
from unittest.mock import MagicMock

import pytest

import client

REPLY = {"candidates": [{"content": {"parts": [{"text": "Hello!"}]}}]}


def fake_response(status, data=None):
    """A stand-in for an httpx response."""
    response = MagicMock()
    response.status_code = status
    response.json.return_value = data or {}
    return response


@pytest.fixture
def key(monkeypatch):
    # TODO 1: set the environment variable GEMINI_API_KEY to "test-key" with monkeypatch.setenv
    pass


def test_reads_the_text(key):
    # TODO 2: make http = MagicMock() whose post returns fake_response(200, REPLY),
    #         then assert that client.ask("Hi", http) returns "Hello!"
    assert False, "TODO 2"


def test_sends_the_key(key):
    # TODO 3: call client.ask("Hi", http), then use http.post.assert_called_once_with(...) to check the URL
    #         (client.URL.format(model="gemini-2.5-flash")), headers={"x-goog-api-key": "test-key"} and the json body
    assert False, "TODO 3"


def test_no_key_raises(monkeypatch):
    # TODO 4: remove GEMINI_API_KEY with monkeypatch.delenv(..., raising=False), then check with
    #         pytest.raises(RuntimeError, match="not set") that client.ask("Hi", MagicMock()) raises
    assert False, "TODO 4"


def test_retries_a_server_error(key):
    # TODO 5: let http.post return fake_response(500) first and fake_response(200, REPLY) second (side_effect),
    #         then check the reply is "Hello!" and http.post.call_count is 2
    assert False, "TODO 5"
