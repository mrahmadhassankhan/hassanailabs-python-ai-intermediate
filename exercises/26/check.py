# Checks exercise 26. Run: python check.py   (checks starter.py)
import os, sys
from decimal import Decimal
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _check import Check, same

c = Check(__file__)
HERE = os.path.dirname(os.path.abspath(__file__))
CALLS, PRICES = os.path.join(HERE, "data", "calls.csv"), os.path.join(HERE, "data", "prices.csv")


@c.test("load_calls parses the dates and fills missing tokens_out with 0")
def _():
    df = c.load().load_calls(CALLS)
    same(str(df["time"].dtype).startswith("datetime64"), True, f"the time column is datetime64 (it is {df['time'].dtype})")
    same(int(df["tokens_out"].isna().sum()), 0, "missing values in tokens_out")
    same(float(df.loc[3, "tokens_out"]), 0.0, "tokens_out of the 429 call")


@c.test("add_cost merges the prices and computes the cost of each call")
def _():
    m = c.load()
    df = m.add_cost(m.load_calls(CALLS), pd.read_csv(PRICES))
    same(len(df), 8, "the number of rows after the merge")
    same(round(float(df.loc[df["ms"] == 2400, "cost"].iloc[0]), 6), 0.005975, "the cost of the 2400 ms pro call")


@c.test("per_model groups by model, most expensive first")
def _():
    m = c.load()
    out = m.per_model(m.add_cost(m.load_calls(CALLS), pd.read_csv(PRICES)))
    same(list(out.index), ["gemini-2.5-pro", "gemini-2.5-flash", "gemini-2.5-flash-lite"], "the order of the models")
    same(out.loc["gemini-2.5-flash", ["calls", "tokens"]].astype(int).tolist(), [4, 3407], "calls and tokens of flash")


@c.test("error_rate is the share of calls that did not return 200")
def _():
    m = c.load()
    same(m.error_rate(m.load_calls(CALLS)), 0.125, "error_rate of the log (1 of 8)")


@c.test("exact_cost uses Decimal and rounds to 6 places")
def _():
    got = c.load().exact_cost(812, 0.30)
    same((type(got).__name__, str(got)), ("Decimal", "0.000244"), "exact_cost(812, 0.30)")


c.done()
