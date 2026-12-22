# Exercise 6: generators for streaming and batching AI data (solution)
# Run: python check.py solution.py


def read_prompts(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                yield line


def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def merge(*streams):
    for stream in streams:
        yield from stream


class Backoff:
    def __init__(self, tries):
        self.tries = tries
        self.done = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.done == self.tries:
            raise StopIteration
        self.done += 1
        return 2 ** (self.done - 1)
