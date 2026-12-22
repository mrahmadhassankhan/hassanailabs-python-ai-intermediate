import logging

logging.basicConfig(level=logging.INFO,                     # show INFO and above
                    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                    datefmt="%H:%M:%S")

logging.debug("prompt built")                               # below INFO: hidden
logging.info("calling model %s", "practice")                # %s is filled in only if the line is shown
logging.warning("reply took %.1f s", 4.2)
logging.error("model returned %d", 500)
logging.critical("no API key: stopping")

tokens, limit = 1200, 1000
print(f"{tokens=}, {limit=}, {tokens > limit=}")            # quick debugging: name=value
