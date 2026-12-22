class Vec:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):                       # for programmers: repr(), the REPL, lists
        return f"Vec({self.x!r}, {self.y!r})"

    def __str__(self):                        # for people: print() and str()
        return f"({self.x}, {self.y})"

    def __add__(self, other):                 # v + w
        if not isinstance(other, Vec):
            return NotImplemented             # "I don't know how": Python tries other options
        return Vec(self.x + other.x, self.y + other.y)

    def __radd__(self, other):                # 0 + v, which sum() does first
        return self if other == 0 else NotImplemented

    def __mul__(self, k):                     # v * 3
        return Vec(self.x * k, self.y * k)

    def __bool__(self):                       # if v: ...  False only for (0, 0)
        return bool(self.x or self.y)

    def __format__(self, spec):               # f"{v:.1f}"
        return f"({self.x:{spec}}, {self.y:{spec}})"


a, b = Vec(1, 2), Vec(3, 4)
print(a + b, a * 3, [a, b])
print(sum([a, b, Vec(5, 5)]))
print(bool(Vec(0, 0)), f"{Vec(1 / 3, 2):.2f}")
