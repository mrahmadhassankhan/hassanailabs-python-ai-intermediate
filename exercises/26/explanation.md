# Exercise 26 explained

A log of model calls is a table, and pandas is the tool for tables in Python. `read_csv` loads it with the right types,
`to_datetime` turns text into real dates (so you can group by hour or day), and `fillna` decides what a missing value
means: here, a failed call produced no output tokens.

`merge` joins two tables on a shared column, like a SQL JOIN: each call gets its model's prices. Column arithmetic is
vectorised, as in NumPy, so the cost of every call is one line. `groupby(...).agg(...)` with named aggregations gives
one row per model with exactly the columns you name.

The mean of a True/False column is the share of True values, a handy trick for rates. Money is computed with
`Decimal`, built from strings, because floats cannot store 0.1 exactly; a report summed over millions of calls would
drift by cents. Pandas columns are floats, which is fine for analysis; use Decimal where money is billed.

Another way for `per_model`: `df.pivot_table(index="model", values=["tokens", "cost"], aggfunc="sum")`.
