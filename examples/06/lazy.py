import sys

squares_list = [n * n for n in range(1_000_000)]     # every value, in memory, now
squares_gen = (n * n for n in range(1_000_000))      # a recipe: values made on demand
print(sys.getsizeof(squares_list), "bytes vs", sys.getsizeof(squares_gen), "bytes")
print(sum(squares_gen))                              # the same answer


def message_ids():                                   # an infinite generator
    n = 1
    while True:
        yield f"msg-{n:04d}"
        n += 1


ids = message_ids()
print(next(ids), next(ids), next(ids))               # take only what you need
