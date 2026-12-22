chunks = [["Python", "is"], ["a", "language"], ["for", "AI"]]
words = [w for chunk in chunks for w in chunk]          # nested: read it like two for loops
print(words)

lengths = {w: len(w) for w in words}                    # a dict comprehension
first_letters = {w[0].lower() for w in words}           # a set comprehension
print(lengths["language"], sorted(first_letters))

labels = ["long" if len(w) > 3 else "short" for w in words]   # a conditional expression inside
print(labels)

texts = ["hi", "Explain RAG in two sentences please", "Summarise this long article"]
busy = [(t, n) for t in texts if (n := len(t.split())) > 3]   # := names a value inside an expression
print(busy)

print(any(len(w) > 7 for w in words), all(w.isalpha() for w in words))
try:
    print(w)                                            # comprehension variables do not leak out
except NameError as e:
    print(e)
print(list(zip(["a", "b"], [1, 2], strict=True)))      # strict=True: lengths must match
