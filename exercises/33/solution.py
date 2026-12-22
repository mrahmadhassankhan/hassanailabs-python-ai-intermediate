"""Exercise 33 (solution): the triage pipeline, one function at a time."""
import os
import sqlite3
from typing import Literal

import httpx
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

LABELS = ["billing", "shipping", "account", "other"]


def load_tickets(path):
    df = pd.read_csv(path, dtype=str).fillna("")
    df["text"] = df["text"].str.strip()
    df = df[df["text"] != ""].drop_duplicates("id")
    return df.sort_values("id").reset_index(drop=True)


class Triage(BaseModel):
    label: Literal["billing", "shipping", "account", "other"]
    confidence: float = Field(ge=0, le=1)


def parse_triage(reply):
    try:
        return Triage.model_validate_json(reply)
    except ValidationError:
        return None


def classify(client, text, model="gemini-2.5-flash"):
    body = {"contents": [{"parts": [{"text": f"Labels: {', '.join(LABELS)}\nMessage: {text}"}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    r = client.post(f"/v1beta/models/{model}:generateContent", json=body)
    r.raise_for_status()
    return parse_triage(r.json()["candidates"][0]["content"]["parts"][0]["text"])


def save(db, ticket_id, triage):
    db.execute("CREATE TABLE IF NOT EXISTS triage (id TEXT PRIMARY KEY, label TEXT, confidence REAL, needs_review INTEGER)")
    label, conf = (triage.label, triage.confidence) if triage else ("other", 0.0)
    db.execute("INSERT OR REPLACE INTO triage VALUES (?, ?, ?, ?)", (ticket_id, label, conf, int(conf < 0.5)))
    db.commit()


def report(db):
    df = pd.read_sql("SELECT label, confidence, needs_review FROM triage", db)
    return (df.groupby("label")
              .agg(tickets=("label", "size"), mean_confidence=("confidence", "mean"), needs_review=("needs_review", "sum"))
              .sort_values("tickets", ascending=False))


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    with httpx.Client(base_url=base, headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}) as client:
        for row in load_tickets("tickets.csv").itertuples():
            save(db, row.id, classify(client, row.text))
    print(report(db))
