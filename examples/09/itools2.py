from itertools import combinations, compress, dropwhile, groupby, permutations, starmap, takewhile

results = [("billing", 3), ("shipping", 1), ("billing", 7), ("account", 2), ("shipping", 9)]
results.sort(key=lambda r: r[0])                          # groupby needs the data sorted by the key
for label, group in groupby(results, key=lambda r: r[0]):
    print(label, [ticket for _, ticket in group])

print(list(combinations(["a", "b", "c"], 2)))             # pairs, order does not matter
print(len(list(permutations(["a", "b", "c"]))))           # every order: 3 * 2 * 1
scores = [0.9, 0.8, 0.4, 0.95]
print(list(takewhile(lambda s: s > 0.5, scores)), list(dropwhile(lambda s: s > 0.5, scores)))
print(list(starmap(pow, [(2, 3), (10, 2)])))              # pow(2, 3), pow(10, 2)
print(list(compress(["q1", "q2", "q3"], [True, False, True])))
