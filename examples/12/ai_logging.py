import json
import logging
import os
import time

os.environ["GEMINI_API_KEY"] = "AIza-FAKE-key-for-this-demo"      # a fake key, for the demo only


class RedactFilter(logging.Filter):
    """Replaces the API key in every log line before it is written."""

    def filter(self, record):
        key = os.environ.get("GEMINI_API_KEY", "")
        message = record.getMessage()
        if key and key in message:
            record.msg, record.args = message.replace(key, "[hidden]"), ()
        return True                                    # True: keep the line


class JsonFormatter(logging.Formatter):
    def format(self, record):                          # one JSON object per line: easy to search later
        data = {"level": record.levelname, "msg": record.getMessage()}
        data.update(getattr(record, "call", {}))
        return json.dumps(data)


log = logging.getLogger("ai")
handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
handler.addFilter(RedactFilter())
log.addHandler(handler)
log.setLevel(logging.INFO)

start = time.perf_counter()
url = f"https://example.invalid/models/practice:generateContent?key={os.environ['GEMINI_API_KEY']}"
log.info("POST %s", url)                               # the key would leak here without the filter
log.info("model call", extra={"call": {"model": "practice", "tokens": 42,
                                         "ms": round((time.perf_counter() - start) * 1000)}})
