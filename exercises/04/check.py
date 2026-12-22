# Checks exercise 4. Run: python check.py   (checks starter.py)
import dataclasses
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("Label is a StrEnum: Label.BILLING == 'billing'")
def _():
    L = c.load().Label
    same([m.value for m in L], ["billing", "shipping", "other"], "the values of Label")
    same(L.BILLING == "billing", True, "Label.BILLING == 'billing'")


@c.test("Example(text, label) works, with tags () by default")
def _():
    m = c.load()
    e = m.Example("Where is my parcel?", m.Label.SHIPPING)
    same((e.text, e.label, e.tags), ("Where is my parcel?", "shipping", ()), "(text, label, tags)")


@c.test("Example is frozen and refuses empty text")
def _():
    m = c.load()
    e = m.Example("hi", m.Label.OTHER)
    try:
        e.text = "changed"
    except dataclasses.FrozenInstanceError:
        pass
    else:
        raise AssertionError("assigning e.text should raise FrozenInstanceError (use frozen=True)")
    try:
        m.Example("   ", m.Label.OTHER)
    except ValueError as err:
        same(str(err), "text must not be empty", "the error message")
    else:
        raise AssertionError("Example('   ', ...) should raise ValueError")


@c.test("each EvalRun has its own examples list")
def _():
    m = c.load()
    a, b = m.EvalRun("practice"), m.EvalRun("flash")
    a.examples.append(m.Example("hi", m.Label.OTHER))
    same(len(b.examples), 0, "the number of examples in the second run")


@c.test("accuracy() and report()")
def _():
    m = c.load()
    run = m.EvalRun("practice", [m.Example("refund", m.Label.BILLING), m.Example("late", m.Label.SHIPPING),
                                 m.Example("hello", m.Label.OTHER)])
    same(run.accuracy(["billing", "other", "other"]), 0.67, "accuracy of 2 right out of 3")
    same(m.EvalRun("x").accuracy([]), 0.0, "accuracy with no examples")
    same(run.report(), {"model": "practice", "size": 3}, "report()")


@c.test("route() uses class patterns")
def _():
    m = c.load()
    same(m.route(m.Example("refund please", m.Label.BILLING)), "billing team", "route of a billing example")
    same(m.route(m.Example("urgent: parcel lost", m.Label.SHIPPING)), "priority queue", "route of an urgent example")
    same(m.route(m.Example("hello", m.Label.OTHER)), "general queue", "route of another example")
    same(m.route("not an example"), "general queue", "route of a plain string")


c.done()
