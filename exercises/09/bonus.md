# Bonus exercise 9: pick the best settings

You ran every prompt with every temperature, and a grader gave each run a score. The results are a list of
`(prompt, temperature, score)` tuples. Write `best_per_prompt(results)` that returns `{prompt: (temperature, score)}`
with the best score for each prompt, using `groupby` and `max(..., key=...)`. Then write `pairs_to_compare(models)` that
returns every pair of models for an A/B comparison, with `itertools.combinations`.

Try it on a few made-up scores and three model names. A solution is in `bonus-solution.py`.
