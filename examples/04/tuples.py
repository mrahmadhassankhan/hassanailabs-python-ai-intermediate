from collections import namedtuple
from typing import NamedTuple


class Usage(NamedTuple):                   # a tuple with names and type hints
    prompt_tokens: int
    output_tokens: int

    @property
    def total(self):
        return self.prompt_tokens + self.output_tokens


Point = namedtuple("Point", "x y")         # the older, one-line way

u = Usage(120, 30)
print(u, u.total, u[0])                    # names AND positions
inp, out = u                               # it unpacks like any tuple
print(inp, out, Point(1, 2))
