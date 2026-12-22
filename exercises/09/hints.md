# Exercise 9 hints

1. A nested comprehension reads like the loops it replaces, in the same order:
   `[item for chunk in chunks for item in chunk]`. A dict comprehension has `key: value` before `for`:
   `{row["id"]: row["text"] for row in rows}`.
2. The walrus operator names a value inside the condition, so you can reuse it in the result:
   `[(t, k) for t in texts if (k := len(t.split())) > n]`. Keep the brackets around `k := ...`.
3. `product(models, temperatures)` gives `(m, t)` pairs. For `groupby`, sort first with
   `sorted(results, key=lambda r: r[0])`, then build `{label: [i for _, i in group] for label, group in groupby(...)}`.
   `accumulate` and `batched` return iterators, so wrap them in `list(...)`.
