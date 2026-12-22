# Checks exercise 9. Run: python check.py   (checks starter.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("flatten and index_by_id")
def _():
    m = c.load()
    same(m.flatten([["a", "b"], [], ["c"]]), ["a", "b", "c"], "flatten([['a', 'b'], [], ['c']])")
    same(m.index_by_id([{"id": 7, "text": "hi"}, {"id": 9, "text": "bye"}]), {7: "hi", 9: "bye"}, "index_by_id(...)")


@c.test("long_prompts keeps texts with more than n words, with their counts")
def _():
    texts = ["hi", "Explain RAG to me please", "one two three"]
    same(c.load().long_prompts(texts, 3), [("Explain RAG to me please", 5)], "long_prompts(texts, 3)")


@c.test("settings_grid uses every combination, models first")
def _():
    got = c.load().settings_grid(["flash", "pro"], [0.0, 1.0])
    same(got, [{"model": "flash", "temperature": 0.0}, {"model": "flash", "temperature": 1.0},
               {"model": "pro", "temperature": 0.0}, {"model": "pro", "temperature": 1.0}], "settings_grid(...)")


@c.test("ids_by_label groups ids under their label")
def _():
    results = [("billing", 3), ("shipping", 1), ("billing", 7), ("account", 2), ("shipping", 9)]
    same(c.load().ids_by_label(results), {"account": [2], "billing": [3, 7], "shipping": [1, 9]}, "ids_by_label(...)")


@c.test("running_totals")
def _():
    same(c.load().running_totals([120, 80, 200]), [120, 200, 400], "running_totals([120, 80, 200])")


@c.test("in_batches")
def _():
    same(c.load().in_batches(range(5), 2), [(0, 1), (2, 3), (4,)], "in_batches(range(5), 2)")


c.done()
