"""Project 2: support ticket triage.   python triage.py tickets.csv --db triage.db"""
import argparse
import os
import sqlite3
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Literal

import httpx
import pandas as pd
from pydantic import BaseModel, Field, ValidationError

LABELS = ["billing", "shipping", "account", "other"]
SCHEMA = {"type": "OBJECT", "properties": {"label": {"type": "STRING", "enum": LABELS},
                                           "confidence": {"type": "NUMBER"}}, "required": ["label", "confidence"]}


class Triage(BaseModel):
    label: Literal["billing", "shipping", "account", "other"]
    confidence: float = Field(ge=0, le=1)


def load_tickets(path):
    df = pd.read_csv(path, dtype=str).fillna("")
    df["text"] = df["text"].str.strip()
    df = df[df["text"] != ""].drop_duplicates("id")
    return df.sort_values("id").reset_index(drop=True)


def classify(client, model, text, tries=3):
    body = {"contents": [{"parts": [{"text": f"Labels: {', '.join(LABELS)}\nMessage: {text}"}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "responseSchema": SCHEMA}}
    for attempt in range(tries):
        r = client.post(f"/v1beta/models/{model}:generateContent", json=body)
        if r.status_code in (429, 500, 503) and attempt < tries - 1:
            time.sleep(0.2 * 2 ** attempt)
            continue
        r.raise_for_status()
        reply = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        try:
            return Triage.model_validate_json(reply)
        except ValidationError:
            return None                                    # stored as needs review, never guessed


def open_db(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS triage (id TEXT PRIMARY KEY, label TEXT, confidence REAL,
                  needs_review INTEGER, model TEXT, at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    return db


def save(db, ticket_id, triage, model):
    label, conf = (triage.label, triage.confidence) if triage else ("other", 0.0)
    db.execute("INSERT OR REPLACE INTO triage (id, label, confidence, needs_review, model) VALUES (?, ?, ?, ?, ?)",
               (ticket_id, label, conf, int(conf < 0.5), model))
    db.commit()


def report(db):
    df = pd.read_sql("SELECT label, confidence, needs_review FROM triage", db)
    return (df.groupby("label")
              .agg(tickets=("label", "size"), mean_confidence=("confidence", "mean"), needs_review=("needs_review", "sum"))
              .sort_values("tickets", ascending=False))


def main():
    parser = argparse.ArgumentParser(description="Sort support tickets into labels with a model.")
    parser.add_argument("tickets")
    parser.add_argument("--db", default="triage.db")
    parser.add_argument("--model", default="gemini-2.5-flash")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    tickets = load_tickets(args.tickets)
    db = open_db(args.db)
    done = {row[0] for row in db.execute("SELECT id FROM triage")}
    todo = tickets[~tickets["id"].isin(done)]
    print(f"{len(tickets)} tickets, {len(todo)} to triage")

    base = os.getenv("AI_BASE_URL", "https://generativelanguage.googleapis.com")
    with httpx.Client(base_url=base, headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "")}, timeout=60) as client:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            results = list(pool.map(lambda text: classify(client, args.model, text), todo["text"]))
    for ticket_id, triage in zip(todo["id"], results):     # one thread writes to SQLite
        save(db, ticket_id, triage, args.model)

    table = report(db)
    print(table.round(2).to_string())
    with open("report.md", "w", encoding="utf-8") as f:
        f.write("# Ticket triage\n\n" + table.round(2).to_string() + "\n")


if __name__ == "__main__":
    main()
