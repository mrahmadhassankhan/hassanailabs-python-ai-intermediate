# Bonus exercise 1: a slim session that knows who is still open (one solution)
import weakref


class SlimSession:
    __slots__ = ("user", "history", "__weakref__")
    live = weakref.WeakSet()                     # class attribute: forgets sessions nobody uses

    def __init__(self, user):
        self.user = user
        self.history = []
        SlimSession.live.add(self)

    @property
    def turns(self):                             # read-only: there is no setter
        return sum(1 for role, _ in self.history if role == "user")


a, b, c = SlimSession("Sara"), SlimSession("Ali"), SlimSession("Zoe")
a.history += [("user", "hi"), ("model", "hello"), ("user", "bye")]
print("Sara's turns:", a.turns)
del c
print("live sessions:", len(SlimSession.live))
try:
    a.mood = "happy"
except AttributeError as e:
    print("Refused:", e)
