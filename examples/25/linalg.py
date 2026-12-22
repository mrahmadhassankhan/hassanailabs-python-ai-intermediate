import numpy as np

a = np.array([1.0, 2.0, 2.0])
b = np.array([2.0, 0.0, 1.0])
print(np.dot(a, b), a @ b)                            # dot product: sum of a[i] * b[i]
print(np.linalg.norm(a))                              # length of the vector: sqrt(1 + 4 + 4)

W = np.array([[1, 0, 1], [0, 1, 0]])                  # 2 x 3 matrix
print(W @ a)                                          # matrix times vector: what a model layer does

scores = np.array([0.2, 0.9, 0.1, 0.7])
print(np.argmax(scores), np.argsort(scores), np.argsort(scores)[::-1][:2])   # best index, order, top 2
