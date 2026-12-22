# Bonus exercise 1: a slim session that knows who is still open

Write `SlimSession`, a smaller version of `ChatSession`:

- Use `__slots__ = ("user", "history", "__weakref__")`, so each object is small and cannot get new attributes by
  mistake. (`__weakref__` is needed for the next point.)
- Keep every live session in a class attribute `live = weakref.WeakSet()`: add `self` in `__init__`. A `WeakSet`
  forgets an object as soon as nothing else uses it, so it never keeps old sessions in memory.
- Add a read-only property `turns`: the number of messages in `history` whose role is `"user"`.

Try it: make three sessions, `del` one, and print `len(SlimSession.live)`: it shows 2.
A solution is in `bonus-solution.py`.
