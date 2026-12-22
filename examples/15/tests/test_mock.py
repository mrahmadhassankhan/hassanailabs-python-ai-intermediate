from unittest.mock import MagicMock, patch

import httpx
import pytest

import client


def fake_response(data, status=200):
    response = MagicMock()                       # a stand-in object: any attribute, any call works
    response.status_code = status
    response.json.return_value = data            # what response.json() returns
    return response


def test_ask_reads_the_text(monkeypatch, reply):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    with patch("client.httpx.post", return_value=fake_response(reply)) as post:   # replace the real call
        assert client.ask("Hi") == "Hello from the model"
    post.assert_called_once_with(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
        headers={"x-goog-api-key": "test-key"},
        json={"contents": [{"parts": [{"text": "Hi"}]}]}, timeout=30)


@patch("client.httpx.post")                      # patch as a decorator: the mock comes in as an argument
def test_network_error(post, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    post.side_effect = httpx.ConnectError("no internet")          # side_effect: raise instead of return
    with pytest.raises(httpx.ConnectError):
        client.ask("Hi")


def test_side_effect_sequence():
    model = MagicMock()
    model.generate.side_effect = ["first", "second"]             # a list: one result per call
    assert [model.generate(), model.generate()] == ["first", "second"]
    assert model.generate.call_count == 2
