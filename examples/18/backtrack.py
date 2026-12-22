import re
import time

bad = re.compile(r"^(a+)+$")                          # nested + : many ways to split the same a's
good = re.compile(r"^a+$")

for n in (16, 20, 22):
    text = "a" * n + "!"                              # almost matches, then fails at the end
    start = time.perf_counter()
    bad.match(text)
    slow = time.perf_counter() - start
    start = time.perf_counter()
    good.match(text)
    fast = time.perf_counter() - start
    print(f"n={n}: nested {'slow' if slow > 100 * fast else 'fast'}, about {slow / fast:,.0f} times slower")
