import time
import timeit

from data import make_docs, make_query
from slow_search import cosine

docs, query = make_docs(1000), make_query()

start = time.perf_counter()
scores = [cosine(query, d) for d in docs]
print(f"perf_counter: 1000 cosines in {time.perf_counter() - start:.3f} s")

seconds = timeit.timeit(lambda: cosine(query, docs[0]), number=1000)
print(f"timeit: one cosine takes {seconds / 1000 * 1e6:.0f} microseconds")
