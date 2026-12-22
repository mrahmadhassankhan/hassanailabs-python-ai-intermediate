import pandas as pd

calls = pd.read_csv("data/calls.csv").fillna({"tokens_out": 0})
prices = pd.read_csv("data/prices.csv")
df = calls[calls["status"] == 200].merge(prices, on="model")
df["cost"] = (df["tokens_in"] * df["price_in"] + df["tokens_out"] * df["price_out"]) / 1_000_000   # dollars

report = df.groupby("model").agg(calls=("cost", "size"), tokens=("tokens_in", "sum"),
                                 mean_ms=("ms", "mean"), cost=("cost", "sum")).sort_values("cost", ascending=False)
report["cost_per_call"] = report["cost"] / report["calls"]
print(report.round({"mean_ms": 0, "cost": 5, "cost_per_call": 5}))
print(f"total: ${df['cost'].sum():.5f} for {len(df)} calls")
