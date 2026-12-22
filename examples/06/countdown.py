class Countdown:
    """An iterator written as a class: __iter__ and __next__."""

    def __init__(self, start):
        self.n = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.n == 0:
            raise StopIteration          # the signal that ends a for loop
        self.n -= 1
        return self.n + 1


def countdown(n):                        # the same thing as a generator function
    while n > 0:
        yield n                          # hand out n, and PAUSE here until next() is called
        n -= 1


print(list(Countdown(3)), list(countdown(3)))
g = countdown(2)
print(type(g).__name__, next(g), next(g))
