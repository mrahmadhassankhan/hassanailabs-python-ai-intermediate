import numpy as np

scores = np.array([0.91, 0.12, 0.55, 0.78, 0.33])
print(scores[0], scores[-1], scores[1:3])            # indexing and slicing, like lists
mask = scores > 0.5                                  # a boolean mask: True where the condition holds
print(mask, scores[mask])
print(scores * 100 - 50)                             # vectorised: no loop, one operation on every item

m = np.arange(6).reshape(2, 3)                       # 6 numbers as 2 rows of 3
print(m)
print(m + np.array([10, 20, 30]))                    # broadcasting: the row is added to every row
print(m.sum(axis=0), m.sum(axis=1), m.mean())        # axis=0 down the columns, axis=1 along the rows
