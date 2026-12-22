import numpy as np

prices = [0.30, 1.25, 0.10]
print(prices * 2)                                    # a list repeats
a = np.array(prices)                                 # an array does maths on every item
print(a * 2)
print(a.dtype, a.shape, a.ndim)                      # type of every item, size per axis, number of axes

grid = np.array([[1, 2, 3], [4, 5, 6]])
print(grid.shape, grid.ndim, grid.dtype)
print(np.zeros(3), np.ones((2, 2)).tolist())
print(np.arange(0, 1, 0.25), np.linspace(0, 1, 5))   # a step, or a number of points
rng = np.random.default_rng(seed=42)                 # a random generator; the seed makes it repeatable
print(rng.random(3).round(3), rng.integers(1, 7, size=5))
