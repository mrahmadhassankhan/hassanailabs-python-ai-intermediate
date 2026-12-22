# Bonus exercise 9: pick the best settings (one solution)
from itertools import combinations, groupby


def best_per_prompt(results):
    ordered = sorted(results, key=lambda r: r[0])
    best = {}
    for prompt, group in groupby(ordered, key=lambda r: r[0]):
        _, temperature, score = max(group, key=lambda r: r[2])
        best[prompt] = (temperature, score)
    return best


def pairs_to_compare(models):
    return list(combinations(models, 2))


results = [("Explain RAG", 0.0, 0.81), ("Explain RAG", 0.7, 0.88), ("Explain RAG", 1.4, 0.52),
           ("Summarise", 0.0, 0.90), ("Summarise", 0.7, 0.86)]
print(best_per_prompt(results))
print(pairs_to_compare(["flash", "pro", "practice"]))
