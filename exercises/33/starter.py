"""Exercise 33: the triage pipeline, one function at a time.  Fill in the five TODOs, then run: python check.py"""
import os
import sqlite3
from typing import Literal

import httpx
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

LABELS = ["billing", "shipping", "account", "other"]


def load_tickets(path):
    # TODO 1: read the CSV with dtype=str, strip the text, drop rows with an empty text, keep the first row of each
    # id, and return them sorted by id with a fresh index (reset_index(drop=True)).
    raise NotImplementedError


class Triage(BaseModel):
    label: Literal["billing", "shipping", "account", "other"]
    confidence: float = Field(ge=0, le=1)


def parse_triage(reply):
    # TODO 2: a Triage from the model's JSON text (Triage.model_validate_json), or None when it does not validate.
    raise NotImplementedError


def classify(client, text, model="gemini-2.5-flash"):
    # TODO 3: POST "Labels: billing, shipping, account, other\nMessage: <text>" to
    # /v1beta/models/{model}:generateContent with temperature 0 and "responseMimeType": "application/json".
    # Return parse_triage of the reply's text.
    raise NotImplementedError


def save(db, ticket_id, triage):
    # TODO 4: create the table triage (id TEXT PRIMARY KEY, label TEXT, confidence REAL, needs_review INTEGER) if it
    # does not exist, then INSERT OR REPLACE one row with placeholders. A None triage is saved as ("other", 0.0).
    # needs_review is 1 when the confidence is below 0.5. Commit.
    raise NotImplementedError


def report(db):
    # TODO 5: read the table with pd.read_sql and group by label: tickets (how many), mean_confidence, needs_review
    # (the sum), with the most tickets first.
    raise NotImplementedError
