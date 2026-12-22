import time

import numpy as np

n = 1_000_000
xs = list(range(n))
arr = np.arange(n)

start = time.perf_counter()
squares = [x * x for x in xs]                          # a Python loop, one number at a time
loop = time.perf_counter() - start

start = time.perf_counter()
squares_np = arr * arr                                 # vectorised: one call, the loop runs in C
vec = time.perf_counter() - start

print(squares[-1] == squares_np[-1], f"vectorised is about {loop / vec:.0f} times faster")
