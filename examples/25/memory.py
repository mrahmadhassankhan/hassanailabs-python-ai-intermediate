from array import array

import numpy as np

v64 = np.ones(768)                                    # one embedding of 768 numbers, float64 by default
v32 = v64.astype(np.float32)
print(v64.dtype, v64.nbytes, "bytes;", v32.dtype, v32.nbytes, "bytes")
print("a million embeddings:", v64.nbytes * 1_000_000 // 2**20, "MiB vs", v32.nbytes * 1_000_000 // 2**20, "MiB")

np.save("vectors.npy", np.stack([v32, v32 * 2]))      # binary file, exact, fast
loaded = np.load("vectors.npy")
print(loaded.shape, loaded.dtype, loaded[1, :3])

raw = array("f", [0.5, 1.5, 2.5])                     # the array module: compact numbers, no NumPy
view = memoryview(raw)                                # a view of the same bytes, no copy
print(raw.itemsize, view.nbytes, view[1], view.format)
