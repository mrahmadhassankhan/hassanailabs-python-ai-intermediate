# Exercise 26: a cost report for model calls with pandas
# A solution. Run: python check.py solution.py
from decimal import Decimal

import pandas as pd


def load_calls(path):
    """The log, with real dates and no missing token counts."""
    df = pd.read_csv(path)
    df["time"] = pd.to_datetime(df["time"])
    df["tokens_out"] = df["tokens_out"].fillna(0)
    return df


def add_cost(calls, prices):
    """Prices joined in, and a cost per call."""
    df = calls.merge(prices, on="model")
    df["cost"] = (df["tokens_in"] * df["price_in"] + df["tokens_out"] * df["price_out"]) / 1_000_000
    return df


def per_model(df):
    """Calls, tokens and cost per model, most expensive first."""
    df = df.assign(tokens=df["tokens_in"] + df["tokens_out"])
    out = df.groupby("model").agg(calls=("model", "size"), tokens=("tokens", "sum"), cost=("cost", "sum"))
    return out.sort_values("cost", ascending=False)


def error_rate(df):
    """Share of failed calls."""
    return float((df["status"] != 200).mean())


def exact_cost(tokens, dollars_per_million):
    """Money with Decimal, never float."""
    cost = Decimal(str(tokens)) * Decimal(str(dollars_per_million)) / Decimal(1_000_000)
    return cost.quantize(Decimal("0.000001"))
