adders = [lambda x: x + i for i in range(3)]         # i is looked up when CALLED, not when made
print([f(10) for f in adders])                       # all three see the last i: 2

fixed = [lambda x, i=i: x + i for i in range(3)]     # a default value is saved when the lambda is made
print([f(10) for f in fixed])
