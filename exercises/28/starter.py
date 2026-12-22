# Exercise 28: a tiny RAG (review of lessons 25 to 28)
# Replace each "raise NotImplementedError". Run: python check.py
# The check passes in a practice embedder: embed(text) gives a list of floats, with no key and no internet.
import numpy as np


def chunk_by_size(text, size, overlap):
    """Pieces of `size` characters; each piece starts `size - overlap` characters after the one before.
    Stop when the rest of the text is already inside the last piece. "abcdefghij", 4, 2 -> abcd cdef efgh ghij."""
    raise NotImplementedError


def chunk_by_paragraph(text):
    """Split at blank lines ("\\n\\n"), strip each paragraph, and drop empty ones and headings (lines that start with #)."""
    raise NotImplementedError


def build_index(docs, embed):
    """docs is {file name: text}. Chunk every text by paragraph, embed every chunk, and return
    {"chunks": [...], "sources": [file name of each chunk], "vectors": a 2-D array of NORMALISED vectors}."""
    raise NotImplementedError


def retrieve(index, question, embed, k=2, threshold=0.5):
    """Score every chunk against the normalised question vector, and return [(chunk, source), ...] for the k best,
    best first, keeping only those whose score is at least `threshold`."""
    raise NotImplementedError


def build_prompt(question, found):
    """None if found is empty. Otherwise the text:
    "Answer only from the context and cite the numbers.\\n\\nContext:\\n[1] chunk (source)\\n[2] ...\\n\\nQuestion: ..."."""
    raise NotImplementedError
