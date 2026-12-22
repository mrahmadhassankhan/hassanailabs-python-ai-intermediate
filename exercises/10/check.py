# Checks exercise 10. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("top_words counts lower-case words")
def _():
    texts = ["The model reads the prompt", "the model answers"]
    same(c.load().top_words(texts, 2), [("the", 3), ("model", 2)], "top_words(texts, 2)")


@c.test("group_by_user keeps each user's texts in order")
def _():
    got = c.load().group_by_user([("sara", "hi"), ("ali", "hello"), ("sara", "refund?")])
    same(got, {"sara": ["hi", "refund?"], "ali": ["hello"]}, "group_by_user(...)")
    same(type(got), dict, "the type of the result")


@c.test("ChatWindow keeps only the last messages")
def _():
    w = c.load().ChatWindow(2)
    for m in ["a", "b", "c"]:
        w.add(m)
    same(w.as_list(), ["b", "c"], "as_list() after adding a, b, c with size 2")


@c.test("ReplyCache drops the least recently used key")
def _():
    r = c.load().ReplyCache(2)
    r.put("q1", "a1")
    r.put("q2", "a2")
    same(r.get("q1"), "a1", "get('q1')")
    r.put("q3", "a3")                      # q2 is now the least recently used
    same((r.get("q2"), r.get("q1"), r.get("q3")), (None, "a1", "a3"), "(get q2, get q1, get q3) after putting q3")
    same(r.get("missing"), None, "get('missing')")


@c.test("best gives the top k names, best first")
def _():
    scores = {"doc1": 0.31, "doc2": 0.92, "doc3": 0.77, "doc4": 0.88}
    same(c.load().best(scores, 2), ["doc2", "doc4"], "best(scores, 2)")


@c.test("cached() calls the function once per different argument")
def _():
    calls = []

    def model(prompt):
        calls.append(prompt)
        return prompt.upper()
    ask = c.load().cached(model)
    same([ask("hi"), ask("hi"), ask("bye")], ["HI", "HI", "BYE"], "three answers")
    same(calls, ["hi", "bye"], "the real calls to the model")
    same(ask.cache_info().hits, 1, "cache_info().hits")


c.done()
