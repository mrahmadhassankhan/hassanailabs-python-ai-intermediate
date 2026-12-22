# Exercise 15 explained

Tests for code that calls an AI model must not call the model: that would need a key, the internet and money, and the
answer would change every run. So `ask` takes the HTTP client as a parameter (`http`), and the tests pass a `MagicMock`
instead. A MagicMock accepts any call and records it; you decide what it returns (`return_value`) or raises
(`side_effect`), and afterwards you ask what happened (`assert_called_once_with`, `call_count`).

`check.py` runs your tests against the real client and against four broken ones. A test that passes everywhere tests
nothing: each of your tests should fail for at least one bug. This idea is called mutation testing.

`monkeypatch.setenv` and `monkeypatch.delenv` change the environment for one test only, so tests never depend on the
key on your own computer.

Another way: `unittest.mock.patch("httpx.post")` replaces a function inside a module, as lesson 15 shows. Passing the
dependency in (dependency injection) is simpler to test and needs no patching, so prefer it in your own code.
