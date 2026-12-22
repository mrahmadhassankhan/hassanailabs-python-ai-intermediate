from pathlib import Path


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:                       # a file object reads one line at a time
            yield line.rstrip("\n")


def all_lines(paths):
    for path in paths:
        yield from read_lines(path)          # hand out everything another generator makes


def questions(lines):
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            yield line


files = sorted(Path("data").glob("questions-*.txt"))
pipeline = questions(all_lines(files))       # nothing has been read yet
for number, q in enumerate(pipeline, 1):     # each line flows through all three steps
    print(number, q)
