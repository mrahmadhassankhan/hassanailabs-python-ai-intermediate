# Exercise 26 hints

1. `load_calls`: `df = pd.read_csv(path)`, then `df["time"] = pd.to_datetime(df["time"])` and
   `df["tokens_out"] = df["tokens_out"].fillna(0)`. `add_cost`: `df = calls.merge(prices, on="model")`, then one line
   of column arithmetic for `df["cost"]`.
2. `per_model`: make a `tokens` column first (`df.assign(tokens=...)` keeps the original unchanged), then
   `df.groupby("model").agg(calls=("model", "size"), tokens=("tokens", "sum"), cost=("cost", "sum"))`, then
   `.sort_values("cost", ascending=False)`.
3. `error_rate`: `(df["status"] != 200)` is a column of True and False, and its `.mean()` is the share of True;
   wrap it in `float`. `exact_cost`: build each `Decimal` from a string, multiply, divide, then `.quantize(...)`.
