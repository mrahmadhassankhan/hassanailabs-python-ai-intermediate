# Exercise 9: comprehensions and itertools for AI data (solution)
# Run: python check.py solution.py
from itertools import accumulate, batched, groupby, product


def flatten(chunks):
    return [item for chunk in chunks for item in chunk]


def index_by_id(rows):
    return {row["id"]: row["text"] for row in rows}


def long_prompts(texts, n):
    return [(t, k) for t in texts if (k := len(t.split())) > n]


def settings_grid(models, temperatures):
    return [{"model": m, "temperature": t} for m, t in product(models, temperatures)]


def ids_by_label(results):
    ordered = sorted(results, key=lambda r: r[0])
    return {label: [i for _, i in group] for label, group in groupby(ordered, key=lambda r: r[0])}


def running_totals(tokens):
    return list(accumulate(tokens))


def in_batches(items, n):
    return list(batched(items, n))
