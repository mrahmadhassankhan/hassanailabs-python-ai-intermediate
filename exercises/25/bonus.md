# Bonus exercise 25: top-k and top-p sampling

Real models do not sample from every word. Write `top_k_sample(words, logits, k, rng)`: keep only the k best words,
softmax their logits, and sample one. Then write `top_p_sample(words, logits, p, rng)`: sort the words by probability,
keep the smallest group whose probabilities add up to at least p (use `np.cumsum`), renormalise, and sample one. Sample
1,000 times from each and count the words with `np.unique(..., return_counts=True)`.

A solution is in `bonus-solution.py`.
