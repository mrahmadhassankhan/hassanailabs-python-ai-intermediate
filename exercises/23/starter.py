# Exercise 23: stream a model's reply piece by piece
# Replace each "raise NotImplementedError". Run: python check.py   (it starts the practice server by itself)
import json
import time


def parse_sse(lines):
    """A generator. For each line that starts with "data: ", yield json.loads of the rest of the line.
    Skip every other line (empty lines separate the events)."""
    raise NotImplementedError


def chunk_text(chunk):
    """The text of one streamed chunk: join the "text" of every part of the first candidate.
    A part with no "text" (for example a functionCall) adds nothing. No candidates gives ""."""
    raise NotImplementedError


def stream_text(client, prompt):
    """A generator. POST to "/models/practice:streamGenerateContent?alt=sse" with client.stream(...) and the body
    {"contents": [{"parts": [{"text": prompt}]}]}, call raise_for_status(), then yield chunk_text of every chunk
    from parse_sse(r.iter_lines()), skipping empty texts."""
    raise NotImplementedError


def show(pieces, write):
    """Call write(piece) for every piece as it arrives, and return the whole text joined with "".join."""
    raise NotImplementedError


def time_to_first(pieces):
    """Return (seconds until the first piece arrived, the whole text). Use time.perf_counter()."""
    raise NotImplementedError
