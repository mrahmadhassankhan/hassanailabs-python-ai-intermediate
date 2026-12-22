# Bonus 15: parametrize with ids, capsys and xfail. Run: pytest -v bonus-solution.py
from unittest.mock import MagicMock

import pytest

import client
from solution import REPLY, fake_response


@pytest.mark.parametrize("model", ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.5-flash-lite"],
                         ids=["flash", "pro", "lite"])
def test_every_model(model, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    http = MagicMock()
    http.post.return_value = fake_response(200, REPLY)
    client.ask("Hi", http, model=model)
    assert http.post.call_args.args[0] == client.URL.format(model=model)


def show(reply):
    print(f"AI: {reply}")


def test_show(capsys):
    show("Hello!")
    assert capsys.readouterr().out == "AI: Hello!\n"


@pytest.mark.xfail(reason="streaming is not written yet")
def test_stream():
    assert client.stream("Hi")
