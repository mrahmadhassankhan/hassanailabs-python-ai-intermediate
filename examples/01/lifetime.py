import sys
import weakref


class Model:
    def __new__(cls, *args):
        print("1. __new__ creates the object")
        return super().__new__(cls)

    def __init__(self, name):
        print("2. __init__ fills it in")
        self.name = name

    def __del__(self):
        print(f"3. {self.name} is freed")


m = Model("practice")
print("references:", sys.getrefcount(m) - 1)   # minus the one getrefcount itself holds
other = m
print("references:", sys.getrefcount(m) - 1)
watch = weakref.ref(m)                          # a weak reference does not keep it alive
del m, other
print("after del:", watch())
