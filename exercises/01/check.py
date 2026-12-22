# Checks exercise 1. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("each session gets its own history list (no shared default)")
def _():
    S = c.load().ChatSession
    a, b = S("Sara"), S("Ali")
    a.history.append(["user", "hi"])
    same(b.history, [], "Ali's history after Sara adds a message")
    start = [["user", "x"]]
    d = S("Zoe", history=start)
    d.history.append(["model", "y"])
    same(start, [["user", "x"]], "the list you passed in (it must be copied, not changed)")


@c.test("the temperature setter refuses 5 and accepts 1.5")
def _():
    s = c.load().ChatSession("Sara", 1.5)
    same(s.temperature, 1.5, "temperature")
    try:
        s.temperature = 5
    except ValueError as e:
        same(str(e), "temperature must be between 0 and 2", "the error message")
    else:
        raise AssertionError("setting temperature to 5 should raise ValueError")


@c.test("ChatSession.opened counts every session made")
def _():
    S = c.load().ChatSession
    before = S.opened
    S("a"), S("b")
    same(S.opened - before, 2, "how much opened grew after 2 new sessions")
    same("opened" in vars(S("c")), False, "whether opened was stored on the object (it belongs to the class)")


@c.test("from_dict makes a session, with temperature 0.7 when it is missing")
def _():
    S = c.load().ChatSession
    s = S.from_dict({"user": "Ali"})
    same((s.user, s.temperature), ("Ali", 0.7), "(user, temperature)")
    same(type(s).__name__, "ChatSession", "the type of the result")


@c.test("clean() works on the class, without an object")
def _():
    same(c.load().ChatSession.clean("  how   are you  "), "how are you", "ChatSession.clean('  how   are you  ')")


@c.test("fork() gives an independent copy, inner lists included")
def _():
    s = c.load().ChatSession("Sara", 0.2)
    s.history.append(["user", "hi"])
    t = s.fork()
    same((t.user, t.temperature, t.history), ("Sara", 0.2, [["user", "hi"]]), "the fork's (user, temperature, history)")
    t.history[0][1] = "changed"
    same(s.history, [["user", "hi"]], "the first session's history after changing the fork")


c.done()
