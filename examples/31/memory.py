import tracemalloc

import numpy as np

from data import make_docs

tracemalloc.start()
docs = make_docs()                                       # 5000 lists of 128 Python floats
lists = tracemalloc.get_traced_memory()[0]
matrix = np.array(docs, dtype=np.float32)                # the same numbers, 4 bytes each
both = tracemalloc.get_traced_memory()[0]
print(f"lists of floats: {lists / 1e6:.1f} MB")
print(f"NumPy float32:   {(both - lists) / 1e6:.1f} MB")
