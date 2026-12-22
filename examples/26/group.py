import pandas as pd

df = pd.read_csv("data/calls.csv")
print(df["model"].value_counts())                        # how many calls per model
summary = df.groupby("model").agg(calls=("ms", "size"), mean_ms=("ms", "mean"), tokens_in=("tokens_in", "sum"))
print(summary.round(0))
