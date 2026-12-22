import sys


class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y


class SlimPoint:
    __slots__ = ("x", "y")                  # only these attributes, and no __dict__

    def __init__(self, x, y):
        self.x, self.y = x, y


class Key:
    def __init__(self, secret):
        self.__secret = secret              # two underscores: the name is mangled


p, s = Point(1, 2), SlimPoint(1, 2)
print(sys.getsizeof(p) + sys.getsizeof(p.__dict__), "bytes vs", sys.getsizeof(s), "bytes")
k = Key("abc123")
print(vars(k))                              # stored as _Key__secret
print(hasattr(k, "__secret"))
