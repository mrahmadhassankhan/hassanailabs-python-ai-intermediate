# Checks exercise 7. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("make_counter() gives a function that counts, and two counters are separate")
def _():
    m = c.load()
    a, b = m.make_counter(), m.make_counter()
    same([a(), a(), a()], [1, 2, 3], "three calls of the first counter")
    same(b(), 1, "the first call of a second counter")


@c.test("@log_calls records (name, args) and keeps the name")
def _():
    m = c.load()

    @m.log_calls
    def ask(prompt, temperature=0.5):
        """Ask the model."""
        return prompt.upper()
    same(ask("hi", temperature=0.1), "HI", "the result of the decorated function")
    same(m.CALLS[-1], ("ask", ("hi",)), "the last entry in CALLS")
    same((ask.__name__, ask.__doc__), ("ask", "Ask the model."), "the name and docstring after decorating")


@c.test("@retry(times=3) succeeds after two ConnectionErrors")
def _():
    tries = []

    @c.load().retry(times=3)
    def flaky(x):
        tries.append(x)
        if len(tries) < 3:
            raise ConnectionError("busy")
        return "ok"
    same(flaky("p"), "ok", "the result")
    same(len(tries), 3, "the number of tries")


@c.test("@retry(times=2) lets the last ConnectionError through, and never retries other errors")
def _():
    tries = []

    @c.load().retry(times=2)
    def down():
        tries.append(1)
        raise ConnectionError("down")
    try:
        down()
    except ConnectionError:
        pass
    else:
        raise AssertionError("after 2 failed tries the ConnectionError should reach the caller")
    same(len(tries), 2, "the number of tries")

    @c.load().retry(times=5)
    def bug():
        tries.append(1)
        raise ValueError("a bug, not a network problem")
    try:
        bug()
    except ValueError:
        same(len(tries), 3, "the tries after a ValueError (it must not be retried)")


@c.test("@tool registers by name and returns the same function")
def _():
    m = c.load()

    def get_weather(city):
        return f"sunny in {city}"
    same(m.tool(get_weather) is get_weather, True, "tool(fn) is fn")
    same(m.TOOLS["get_weather"]("Lahore"), "sunny in Lahore", "TOOLS['get_weather']('Lahore')")


@c.test("make_scalers() has no late binding bug")
def _():
    same([f(10) for f in c.load().make_scalers()], [0, 10, 20], "[f(10) for f in make_scalers()]")


c.done()
