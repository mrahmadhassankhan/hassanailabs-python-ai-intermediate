import pandas as pd

df = pd.read_csv("data/calls.csv")
print(df["tokens_out"].isna().sum(), "missing")          # the 429 call has no output tokens
df["tokens_out"] = df["tokens_out"].fillna(0)            # fill them with 0 (or dropna() to remove the row)
df["family"] = df["model"].map(lambda m: m.removeprefix("gemini-2.5-"))   # map: one value at a time
df["time"] = pd.to_datetime(df["time"])                  # text -> real dates
print(df["time"].dt.hour.unique().tolist(), df["family"].unique().tolist())

prices = pd.read_csv("data/prices.csv")
df = df.merge(prices, on="model")                        # join the two tables on the model column
print(df[["model", "price_in", "price_out"]].head(2))

ratings = pd.read_json("data/feedback.jsonl", lines=True)                 # JSON Lines, one row per line
print(ratings.shape, ratings["rating"].mean())
df.to_csv("data/clean.csv", index=False)
df.head(1).to_json("data/first.json", orient="records", date_format="iso")
print(open("data/first.json").read()[:70])
