from functools import cmp_to_key, partial, reduce, singledispatch
from operator import itemgetter


def ask(prompt, model, temperature):
    return f"[{model} @ {temperature}] {prompt}"


creative = partial(ask, model="pro", temperature=1.2)     # fix some arguments now
print(creative("Write a poem"))

usage = [{"tokens": 120}, {"tokens": 80}, {"tokens": 200}]
print(reduce(lambda total, u: total + u["tokens"], usage, 0))   # fold a list into one value


@singledispatch                                            # pick the version by the argument's type
def to_text(value):
    return str(value)


@to_text.register
def _(value: list):
    return "\n".join(to_text(v) for v in value)


@to_text.register
def _(value: dict):
    return f"{value['role']}: {value['text']}"


print(to_text([{"role": "user", "text": "hi"}, {"role": "model", "text": "hello"}, 42]))

models = [{"name": "pro", "score": 0.9}, {"name": "flash", "score": 0.9}, {"name": "lite", "score": 0.7}]
print([m["name"] for m in sorted(models, key=itemgetter("score"), reverse=True)])   # stable: pro before flash
by_length = sorted(["ccc", "a", "bb"], key=cmp_to_key(lambda a, b: len(a) - len(b)))   # an old-style compare
print(by_length)
