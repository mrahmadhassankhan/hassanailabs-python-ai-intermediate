"""Bonus 33 (solution): review the uncertain tickets by hand.   python bonus-solution.py (after the lesson's run)"""
import sqlite3
import sys

LABELS = ["billing", "shipping", "account", "other"]


def review(db, tickets, ask=input):
    cols = [r[1] for r in db.execute("PRAGMA table_info(triage)")]
    if "by" not in cols:
        db.execute("ALTER TABLE triage ADD COLUMN by TEXT DEFAULT 'model'")
    rows = db.execute("SELECT id FROM triage WHERE needs_review = 1 ORDER BY id").fetchall()
    for (ticket_id,) in rows:
        answer = ask(f"{ticket_id}: {tickets.get(ticket_id, '?')}\nLabel ({', '.join(LABELS)}) or Enter to skip: ").strip()
        if answer in LABELS:
            db.execute("UPDATE triage SET label = ?, confidence = 1.0, needs_review = 0, by = 'person' WHERE id = ?",
                       (answer, ticket_id))
    db.commit()


if __name__ == "__main__":
    import pandas as pd
    path = sys.argv[1] if len(sys.argv) > 1 else "../../examples/33/triage.db"
    tickets = dict(pd.read_csv("../../examples/33/tickets.csv", dtype=str).fillna("")[["id", "text"]].values)
    db = sqlite3.connect(path)
    review(db, tickets)
    print(db.execute("SELECT id, label, by FROM triage WHERE by = 'person'").fetchall())
