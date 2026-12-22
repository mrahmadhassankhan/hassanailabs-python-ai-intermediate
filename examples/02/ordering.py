from functools import total_ordering


@total_ordering                               # writes <=, > and >= from == and <
class ModelVersion:
    def __init__(self, text):                 # "2.5" -> (2, 5)
        self.parts = tuple(int(p) for p in text.split("."))

    def __eq__(self, other):
        return self.parts == other.parts

    def __lt__(self, other):
        return self.parts < other.parts

    def __repr__(self):
        return "v" + ".".join(map(str, self.parts))


versions = [ModelVersion(t) for t in ["2.5", "1.10", "2.0", "1.9"]]
print(sorted(versions), max(versions))
print(ModelVersion("1.10") >= ModelVersion("1.9"))
print(sorted(["2.5", "1.10", "2.0", "1.9"]))   # as plain text, 1.10 sorts first: wrong
