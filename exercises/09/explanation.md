# Exercise 9 explained

Comprehensions build a list, dict or set in one expression. They are clearer than a loop when the work is "transform
and filter"; when there are several steps, side effects or error handling, a normal loop reads better.

The walrus operator `:=` assigns inside an expression, so the word count is computed once and used twice: in the
condition and in the result.

`itertools` works on any iterable and returns lazy iterators. `product` replaces nested loops over settings (a grid
search over models and temperatures), `batched` splits work into fixed-size groups (requests per batch), and
`accumulate` gives running totals (tokens used so far).

`groupby` only groups ITEMS NEXT TO EACH OTHER, so the data must be sorted by the same key first. Python's sort is
stable: items with the same label keep their original order, which is why the ids stay in order.

Another way to write `ids_by_label` without sorting: a `defaultdict(list)` (lesson 10), appending each id to its label.
