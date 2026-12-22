import logging
from pathlib import Path

log = logging.getLogger(__name__)                 # one logger per module, named after it
log.setLevel(logging.DEBUG)

screen = logging.StreamHandler()                  # a handler decides WHERE lines go
screen.setLevel(logging.WARNING)                  # the screen gets only the important ones
screen.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))

file = logging.FileHandler("app.log", mode="w", encoding="utf-8")
file.setFormatter(logging.Formatter("%(levelname)-8s %(name)s %(funcName)s: %(message)s"))
log.addHandler(screen)
log.addHandler(file)


def parse(reply):
    log.debug("parsing %d characters", len(reply))
    try:
        return int(reply)
    except ValueError:
        log.exception("reply was not a number")   # ERROR level, plus the traceback
        return None


parse("42")
parse("forty-two")
print("--- app.log ---")
print(Path("app.log").read_text(encoding="utf-8").strip())
