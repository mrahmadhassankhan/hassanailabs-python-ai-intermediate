import logging
import logging.config
from pathlib import Path

logging.config.dictConfig({                      # the whole setup as data (it could come from a file)
    "version": 1,
    "formatters": {"short": {"format": "%(levelname)s %(message)s"}},
    "handlers": {
        "rotating": {"class": "logging.handlers.RotatingFileHandler", "filename": "calls.log",
                     "maxBytes": 200, "backupCount": 2, "formatter": "short"},
    },
    "root": {"level": "INFO", "handlers": ["rotating"]},
})

for i in range(1, 16):
    logging.info("call %02d to the practice model", i)
print(sorted(p.name for p in Path(".").glob("calls.log*")))   # full files roll over to .1 and .2
print(Path("calls.log").read_text().splitlines()[-1])
for p in Path(".").glob("calls.log*"):
    p.unlink()
