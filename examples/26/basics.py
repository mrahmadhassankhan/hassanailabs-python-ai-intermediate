import pandas as pd

s = pd.Series([930, 2400, 870], name="ms")              # one column: values with an index
print(s.mean(), s.max())

df = pd.read_csv("data/calls.csv")                       # a whole table: a DataFrame
print(df.shape)
print(df.head(3))
df.info()                                                # columns, types and missing values
print(df[["tokens_in", "ms"]].describe().round(0).loc[["count", "mean", "max"]])
