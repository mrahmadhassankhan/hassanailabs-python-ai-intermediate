from contextlib import ExitStack
from pathlib import Path

with (                                                   # several context managers in one with statement
    open("data/a.txt", encoding="utf-8") as first,
    open("data/b.txt", encoding="utf-8") as second,
):
    print(first.read().strip(), "|", second.read().strip())

paths = sorted(Path("data").glob("*.txt"))               # how many? only known at run time
with ExitStack() as stack:
    files = [stack.enter_context(open(p, encoding="utf-8")) for p in paths]
    print(len(files), "files open:", [f.readline().split()[0] for f in files])
print("all closed:", all(f.closed for f in files))
