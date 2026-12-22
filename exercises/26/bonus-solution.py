# Bonus 26: cost per hour in Pakistan time.
import pandas as pd

from solution import add_cost, load_calls

df = add_cost(load_calls("data/calls.csv"), pd.read_csv("data/prices.csv"))
df["local"] = df["time"].dt.tz_localize("UTC").dt.tz_convert("Asia/Karachi")
report = df.groupby(df["local"].dt.hour).agg(calls=("cost", "size"), cost=("cost", "sum"))
report.index.name = "hour (Karachi)"
print(report.round(5))
report.to_csv("cost_by_hour.csv")
print(report.reset_index().to_json(orient="records"))
