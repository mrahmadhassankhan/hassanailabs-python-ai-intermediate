# Checks exercise 2. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


def P(text):
    return c.load().Prompt(text)


@c.test("repr() and len() (words, not characters)")
def _():
    same(repr(P("Hi   there")), "Prompt('Hi there')", "repr(Prompt('Hi   there'))")
    same(len(P("Summarise this text please")), 4, "len(Prompt('Summarise this text please'))")


@c.test("+ works with a Prompt and with a str, and gives a new Prompt")
def _():
    a = P("You are a tutor.")
    same(repr(a + P("Explain lists.")), "Prompt('You are a tutor. Explain lists.')", "a + Prompt('Explain lists.')")
    same(repr(a + "Be brief."), "Prompt('You are a tutor. Be brief.')", "a + 'Be brief.'")
    same(a.text, "You are a tutor.", "a.text after the additions (a must not change)")
    try:
        a + 5
    except TypeError:
        pass
    else:
        raise AssertionError("Prompt + 5 should raise TypeError (return NotImplemented)")


@c.test("'word' in prompt ignores case")
def _():
    p = P("I want a REFUND for my order")
    same(("refund" in p, "pizza" in p), (True, False), "('refund' in p, 'pizza' in p)")


@c.test("prompt[0] is a word, prompt[1:3] is a Prompt")
def _():
    p = P("one two three four")
    same(p[0], "one", "p[0]")
    same(p[-1], "four", "p[-1]")
    same(repr(p[1:3]), "Prompt('two three')", "p[1:3]")


@c.test("== compares text, and equal prompts count once in a set")
def _():
    same(P("hi there") == P("hi   there"), True, "Prompt('hi there') == Prompt('hi   there')")
    same(P("a") == "a", False, "Prompt('a') == 'a'")
    same(len({P("hi"), P("hi"), P("bye")}), 2, "the size of {Prompt('hi'), Prompt('hi'), Prompt('bye')}")
    cache = {P("hi"): "Hello!"}
    same(cache.get(P("hi")), "Hello!", "a dict lookup with an equal Prompt")


@c.test("an empty prompt is False")
def _():
    same((bool(P("   ")), bool(P("x"))), (False, True), "(bool(Prompt('   ')), bool(Prompt('x')))")


c.done()
