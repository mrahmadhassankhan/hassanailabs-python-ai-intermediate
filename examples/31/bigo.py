import timeit

words = [f"word{i}" for i in range(100_000)]
as_set = set(words)
for name, box in [("list", words), ("set", as_set)]:
    seconds = timeit.timeit(lambda: "word99999" in box, number=100) / 100
    print(f"in a {name}: {seconds * 1e6:10.2f} microseconds per lookup")


def plus(parts):
    text = ""
    for p in parts:
        text += p + "\n"
    return text


def joined(parts):
    return "\n".join(parts) + "\n"


print(f"+=:   {timeit.timeit(lambda: plus(words), number=10) / 10 * 1000:.1f} ms to build the text")
print(f"join: {timeit.timeit(lambda: joined(words), number=10) / 10 * 1000:.1f} ms to build the text")
