# Bonus exercise 4: token usage records (one solution)
from dataclasses import replace
from typing import NamedTuple

from solution import Example, Label


class Usage(NamedTuple):
    prompt_tokens: int
    output_tokens: int

    @property
    def total(self):
        return self.prompt_tokens + self.output_tokens


def add_usage(usages):
    return Usage(sum(u.prompt_tokens for u in usages), sum(u.output_tokens for u in usages))


def cost(usage, per_million):
    return round(usage.total * per_million / 1_000_000, 6)


day = add_usage([Usage(120, 30), Usage(800, 210), Usage(64, 12)])
print(day, day.total, cost(day, 0.30))

base = Example("My card was charged twice", Label.BILLING)
variants = [replace(base, tags=(t,)) for t in ("short", "angry", "polite")]
print(variants[1])
print(base.tags)
