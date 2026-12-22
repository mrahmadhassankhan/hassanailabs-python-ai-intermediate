import io
from contextlib import contextmanager, nullcontext, redirect_stdout, suppress

settings = {"model": "gemini-2.5-pro", "temperature": 0.7}


@contextmanager
def temporary(key, value):                  # a context manager written as a generator
    old = settings[key]
    settings[key] = value                   # code before yield = __enter__
    try:
        yield settings
    finally:
        settings[key] = old                 # code after yield = __exit__, even after an error


with temporary("model", "practice"):
    print("inside:", settings["model"])
print("after:", settings["model"])

with suppress(FileNotFoundError):           # ignore one kind of error, on purpose
    open("no-such-cache.json")
print("missing cache ignored")

buffer = io.StringIO()
with redirect_stdout(buffer):               # capture everything print() writes
    print("hello from a noisy library")
print("captured:", repr(buffer.getvalue()))

with nullcontext("no lock needed") as value:     # a do-nothing stand-in
    print(value)
