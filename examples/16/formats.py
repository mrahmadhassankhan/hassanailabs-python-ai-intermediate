import csv
import json
from datetime import date, datetime
from pathlib import Path

row = {"q": "سلام کیسے ہو؟", "day": date(2026, 12, 21)}
print(json.dumps(row, default=str))                              # default=: how to turn a date into JSON
print(json.dumps(row, default=str, ensure_ascii=False))          # keep Urdu readable

with open("calls.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["model", "prompt"], quoting=csv.QUOTE_ALL)
    writer.writeheader()
    writer.writerow({"model": "practice", "prompt": 'Say "hi", then stop'})
print(Path("calls.csv").read_text(encoding="utf-8"), end="")
with open("calls.csv", newline="", encoding="utf-8") as f:
    print(next(csv.DictReader(f))["prompt"])

when = datetime.strptime("21/12/2026 14:05", "%d/%m/%Y %H:%M")    # text -> datetime, with a format
print(when, when.strftime("%A"))
Path("calls.csv").unlink()
