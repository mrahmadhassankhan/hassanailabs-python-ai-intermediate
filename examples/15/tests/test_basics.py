import json

import pytest

from client import cost, get_key, label, show


@pytest.mark.parametrize("text, expected", [
    ("Please refund me", "billing"),
    ("Error 500 when I log in", "bug"),
    ("What are your hours?", "other"),
], ids=["refund", "error", "question"])
def test_label(text, expected):
    assert label(text) == expected


def test_cost_is_close(prices):
    assert cost(1000, prices["gemini-2.5-flash"]) == pytest.approx(0.0003)   # floats: approx, never ==


def test_show_prints(capsys):
    show("  Hi there  ")
    assert capsys.readouterr().out == "AI: Hi there\n"                       # capsys catches what print wrote


def test_key_from_env(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")                           # undone after the test
    assert get_key() == "test-key"


def test_history(history):
    assert json.loads(history.read_text())[0]["text"] == "hi"


@pytest.mark.skip(reason="needs a real key: run by hand")
def test_real_api():
    ...


@pytest.mark.xfail(reason="labels in Urdu are not supported yet")
def test_urdu_label():
    assert label("mujhe refund chahiye") == "billing" and label("app band ho jati hai") == "bug"
