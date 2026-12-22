# Exercise 15: tests for an AI client, without a key and without the internet.
# A solution. Run: python check.py solution.py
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
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")


def test_reads_the_text(key):
    http = MagicMock()
    http.post.return_value = fake_response(200, REPLY)
    assert client.ask("Hi", http) == "Hello!"


def test_sends_the_key(key):
    http = MagicMock()
    http.post.return_value = fake_response(200, REPLY)
    client.ask("Hi", http)
    http.post.assert_called_once_with(client.URL.format(model="gemini-2.5-flash"),
                                      headers={"x-goog-api-key": "test-key"},
                                      json={"contents": [{"parts": [{"text": "Hi"}]}]})


def test_no_key_raises(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="not set"):
        client.ask("Hi", MagicMock())


def test_retries_a_server_error(key):
    http = MagicMock()
    http.post.side_effect = [fake_response(500), fake_response(200, REPLY)]
    assert client.ask("Hi", http) == "Hello!"
    assert http.post.call_count == 2
