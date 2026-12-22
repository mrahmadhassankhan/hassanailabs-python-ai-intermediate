# Checks exercise 6. Run: python check.py   (checks starter.py)
import inspect
import itertools
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)


@c.test("read_prompts is a generator that skips blanks and # comments")
def _():
    m = c.load()
    same(inspect.isgeneratorfunction(m.read_prompts), True, "whether read_prompts uses yield")
    got = list(m.read_prompts(os.path.join(c.dir, "prompts.txt")))
    same(got, ["Summarise this email in one sentence.", 'Translate "good morning" into French.',
               "List three uses of embeddings."], "the prompts read from prompts.txt")


@c.test("batches(range(7), 3) gives [0, 1, 2], [3, 4, 5], [6]")
def _():
    same(list(c.load().batches(range(7), 3)), [[0, 1, 2], [3, 4, 5], [6]], "list(batches(range(7), 3))")
    same(list(c.load().batches([], 3)), [], "list(batches([], 3))")


@c.test("batches is lazy: it works on an endless stream")
def _():
    endless = itertools.count(1)
    first_two = list(itertools.islice(c.load().batches(endless, 2), 2))
    same(first_two, [[1, 2], [3, 4]], "the first two batches of an endless count")


@c.test("merge chains streams with yield from")
def _():
    m = c.load()
    same(list(m.merge(["a", "b"], (x for x in "cd"), [])), ["a", "b", "c", "d"], "list(merge(...))")
    same(inspect.isgeneratorfunction(m.merge), True, "whether merge uses yield")


@c.test("Backoff(4) gives 1, 2, 4, 8")
def _():
    same(list(c.load().Backoff(4)), [1, 2, 4, 8], "list(Backoff(4))")
    same(list(c.load().Backoff(0)), [], "list(Backoff(0))")


@c.test("a Backoff is its own iterator, and is used up after one loop")
def _():
    b = c.load().Backoff(2)
    same(iter(b) is b, True, "iter(b) is b")
    same((next(b), next(b)), (1, 2), "two calls of next(b)")
    try:
        next(b)
    except StopIteration:
        pass
    else:
        raise AssertionError("a third next(b) should raise StopIteration")


c.done()
