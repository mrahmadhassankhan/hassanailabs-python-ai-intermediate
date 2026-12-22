# Bonus exercise 15: one test, many models

Write `test_every_model` with `@pytest.mark.parametrize("model", [...], ids=[...])` for three model names. Each case
checks that `client.ask("Hi", http, model=model)` calls the URL of that model. Then add a test that uses `capsys` on a
small function `show(reply)` that prints `AI: <reply>`, and one test marked `@pytest.mark.xfail` for a feature that is not
written yet. Run `pytest -v bonus-solution.py` and read the ids in the output.

A solution is in `bonus-solution.py`.
