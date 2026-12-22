# Exercise 25 explained

A language model ends every step with one score (a logit) per word in its vocabulary. Softmax turns those scores into
probabilities: `exp` makes them positive and stretches the gaps, and dividing by the sum makes them add up to 1. The
temperature divides the scores first: below 1 the best word gets even more likely (steady answers), above 1 the others
catch up (more varied answers). That is exactly the `temperature` setting of the Gemini API.

Subtracting the maximum before `exp` is the standard trick: `exp(1000)` overflows to infinity, but `exp(0)` and
`exp(-1)` do not, and the ratios stay the same.

NumPy works on whole arrays at once (vectorised), so there are no Python loops: the work runs in compiled code and is
much faster. `keepdims=True` keeps the norms as a column, so broadcasting divides each row by its own length.

`default_rng(seed)` makes random choices repeatable, which tests need. Another way to pick the next word is greedy:
`words[np.argmax(p)]`, which is what temperature 0 means.
