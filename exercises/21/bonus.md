# Bonus exercise 21: three real calls at once

Start the practice server (`python practice/practice_ai.py`) and write `ask_three()` with `httpx.AsyncClient` that asks
three questions with `asyncio.gather`, each containing `[practice:slow-1]` so every answer takes one second. Time it
with your `Timer`: it should take about one second, not three. Then do the same with a plain `for` loop and `await`,
and compare.

A solution is in `bonus-solution.py`.
