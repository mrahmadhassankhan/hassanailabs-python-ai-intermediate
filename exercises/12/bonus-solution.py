# Bonus exercise 12: a JSON Lines log of model calls (one solution)
import json
import logging
import os
import tempfile


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"time": round(record.created, 3), "level": record.levelname, "message": record.getMessage()}
        data.update(getattr(record, "call", {}))
        return json.dumps(data)


def summarise(path):
    calls = [json.loads(line) for line in open(path, encoding="utf-8")]
    return {"calls": len(calls), "tokens": sum(c["tokens"] for c in calls), "slowest_ms": max(c["ms"] for c in calls)}


path = os.path.join(tempfile.mkdtemp(), "calls.jsonl")
log = logging.getLogger("calls")
handler = logging.FileHandler(path, encoding="utf-8")
handler.setFormatter(JsonFormatter())
log.addHandler(handler)
log.setLevel(logging.INFO)
for tokens, ms in [(42, 120), (300, 900), (18, 80), (77, 210), (150, 640)]:
    log.info("model call", extra={"call": {"model": "practice", "tokens": tokens, "ms": ms}})
handler.close()
print(summarise(path))
