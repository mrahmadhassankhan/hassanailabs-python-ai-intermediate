words = ["stream", "every", "token"]
it = iter(words)                    # an iterator: it remembers where it is
print(next(it), next(it), next(it))
try:
    next(it)                        # nothing left
except StopIteration:
    print("StopIteration: the iterator is used up")

nums = range(3)                     # range is ITERABLE, but not an iterator
print(list(nums), list(nums))       # so it can be looped again and again
try:
    next(nums)
except TypeError as e:
    print(e)
gen = (n * n for n in range(3))     # a generator IS an iterator
print(list(gen), list(gen))         # the second time it is exhausted: []
