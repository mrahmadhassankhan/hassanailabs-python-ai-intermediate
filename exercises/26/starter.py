# Exercise 26: a cost report for model calls with pandas
# Replace each "raise NotImplementedError". Run: python check.py
from decimal import Decimal

import pandas as pd


def load_calls(path):
    """read_csv the log, turn the "time" column into datetimes with pd.to_datetime, fill missing "tokens_out" with 0,
    and return the DataFrame."""
    raise NotImplementedError


def add_cost(calls, prices):
    """Merge prices (columns model, price_in, price_out: dollars per million tokens) into calls on "model", and add a
    column "cost" = (tokens_in * price_in + tokens_out * price_out) / 1_000_000. Return the new DataFrame."""
    raise NotImplementedError


def per_model(df):
    """One row per model (groupby and agg) with the columns calls (how many rows), tokens (sum of tokens_in plus
    tokens_out) and cost (sum), sorted by cost, highest first."""
    raise NotImplementedError


def error_rate(df):
    """The share of calls whose status is not 200, as a float between 0 and 1."""
    raise NotImplementedError


def exact_cost(tokens, dollars_per_million):
    """The exact cost with Decimal: Decimal(str(tokens)) * Decimal(str(dollars_per_million)) / Decimal(1_000_000),
    rounded with .quantize(Decimal("0.000001"))."""
    raise NotImplementedError
