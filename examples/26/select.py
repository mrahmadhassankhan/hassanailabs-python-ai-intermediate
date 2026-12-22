import pandas as pd

df = pd.read_csv("data/calls.csv")
print(df["model"].head(2).tolist())                      # one column: a Series
print(df.loc[1, "ms"], df.iloc[0, 1])                    # loc: by label, iloc: by position
slow = df[(df["ms"] > 900) & (df["status"] == 200)]      # filter rows with conditions (& and |, in brackets)
print(slow[["model", "ms"]])
df["tokens"] = df["tokens_in"] + df["tokens_out"]        # a new column from old ones
print(df.sort_values("tokens", ascending=False)[["model", "tokens"]].head(3))
