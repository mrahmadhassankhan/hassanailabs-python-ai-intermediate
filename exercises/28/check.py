# Checks exercise 28. Run: python check.py   (checks starter.py)
import os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "practice"))
from _check import Check, same
from embedder import embed          # the practice embedder: no key, no internet

c = Check(__file__)
DOCS = {"refunds.md": "# Refunds\n\nYou can ask for a refund within 14 days of payment.\n\n"
                      "A refund takes 5 to 7 working days to reach your bank.\n",
        "account.md": "# Account\n\nReset your password from the login page.\n"}


@c.test("chunk_by_size overlaps, and chunk_by_paragraph drops headings")
def _():
    m = c.load()
    same(m.chunk_by_size("abcdefghij", 4, 2), ["abcd", "cdef", "efgh", "ghij"], 'chunk_by_size("abcdefghij", 4, 2)')
    same(m.chunk_by_paragraph(DOCS["refunds.md"]), ["You can ask for a refund within 14 days of payment.",
                                                   "A refund takes 5 to 7 working days to reach your bank."],
         "chunk_by_paragraph of the refunds note")


@c.test("build_index keeps chunks, sources and normalised vectors")
def _():
    index = c.load().build_index(DOCS, embed)
    same(index["sources"], ["refunds.md", "refunds.md", "account.md"], "the sources")
    same(index["vectors"].shape, (3, 20), "the shape of the vectors")
    same(np.round(np.linalg.norm(index["vectors"], axis=1), 6).tolist(), [1.0, 1.0, 1.0], "the lengths of the vectors")


@c.test("retrieve finds the right chunk with its source")
def _():
    m = c.load()
    index = m.build_index(DOCS, embed)
    same(m.retrieve(index, "I forgot my password", embed, k=1), [("Reset your password from the login page.", "account.md")],
         'retrieve(index, "I forgot my password", k=1)')


@c.test("retrieve returns nothing below the threshold")
def _():
    m = c.load()
    same(m.retrieve(m.build_index(DOCS, embed), "What is the weather in Paris?", embed), [], "retrieve of an unrelated question")


@c.test("build_prompt numbers the context, names the sources, or gives None")
def _():
    m = c.load()
    got = m.build_prompt("How long?", [("A refund takes 5 to 7 days.", "refunds.md")])
    same(got, "Answer only from the context and cite the numbers.\n\nContext:\n[1] A refund takes 5 to 7 days. "
              "(refunds.md)\n\nQuestion: How long?", "build_prompt(...)")
    same(m.build_prompt("How long?", []), None, "build_prompt with nothing found")


c.done()
