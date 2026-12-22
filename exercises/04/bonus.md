# Bonus exercise 4: token usage records

Write `class Usage(NamedTuple)` with `prompt_tokens` and `output_tokens` (both int) and a `total` property.
Then write `add_usage(usages)` that returns ONE `Usage` with the sums of both fields, and `cost(usage, per_million)`
that returns the price of `total` tokens when one million tokens cost `per_million` dollars, rounded to 6 places.

Then use `dataclasses.replace` on a frozen `Example` from the exercise to make three variants of one test message with
different tags, and check that the original did not change. A solution is in `bonus-solution.py`.
