# Checks exercise 8. Run: python check.py   (checks starter.py)
import time
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("Timer gives itself to 'as' and measures the block")
def _():
    with c.load().Timer() as t:
        time.sleep(0.05)
    same(0.05 <= t.seconds < 1, True, f"whether t.seconds ({getattr(t, 'seconds', None)}) is about 0.05")


@c.test("Timer lets errors through, and still sets seconds")
def _():
    t = c.load().Timer()
    try:
        with t:
            raise ValueError("boom")
    except ValueError:
        same(hasattr(t, "seconds"), True, "whether seconds was set after the error")
    else:
        raise AssertionError("the ValueError was swallowed: __exit__ must return False")


@c.test("temporary() changes a setting and puts it back, even after an error")
def _():
    m = c.load()
    s = {"model": "pro"}
    with m.temporary(s, "model", "practice"):
        same(s["model"], "practice", "the model inside the block")
    same(s, {"model": "pro"}, "the settings after the block")
    try:
        with m.temporary(s, "model", "practice"):
            raise RuntimeError("fail")
    except RuntimeError:
        pass
    same(s, {"model": "pro"}, "the settings after an error inside the block")
    with m.temporary(s, "top_k", 40):
        same(s["top_k"], 40, "a new key inside the block")
    same(s, {"model": "pro"}, "the settings after a new key's block (the key must be removed)")


@c.test("Budget swallows BudgetExceeded and sets stopped")
def _():
    m = c.load()
    with m.Budget(100) as b:
        b.spend(60)
        b.spend(30)
        same((b.used, b.stopped), (90, False), "(used, stopped) under the limit")
        b.spend(20)
        raise AssertionError("spend(20) should have stopped the block with BudgetExceeded")
    same((b.used, b.stopped), (110, True), "(used, stopped) after going over")


@c.test("Budget does not swallow other errors")
def _():
    try:
        with c.load().Budget(10):
            raise KeyError("text")
    except KeyError:
        pass
    else:
        raise AssertionError("a KeyError inside the block must reach the caller")


@c.test("first_long finds the first long word, or None")
def _():
    m = c.load()
    same(m.first_long(["hi", "embedding", "vector"], 5), "embedding", "first_long([...], 5)")
    same(m.first_long(["hi", "ok"], 5), None, "first_long(['hi', 'ok'], 5)")


c.done()
