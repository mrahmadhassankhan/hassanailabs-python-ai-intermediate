from itertools import (accumulate, batched, chain, count, cycle, islice, pairwise, repeat,
                       zip_longest)

prompts = [f"prompt {i}" for i in range(1, 8)]
print(list(batched(prompts, 3)))                          # groups of 3 (Python 3.12+)
print(list(chain(["sys"], ["a", "b"])), list(chain.from_iterable([[1, 2], [3]])))
print(list(islice(count(100), 3)))                        # the first 3 of an endless counter
print(list(islice(cycle(["flash", "pro"]), 5)))           # round robin between two models
print(list(repeat("retry", 2)))
print(list(accumulate([120, 80, 200])))                   # running total of tokens
print(list(pairwise([10, 13, 19])))                       # neighbours: (10, 13), (13, 19)
print(list(zip_longest(["q1", "q2", "q3"], ["a1"], fillvalue="-")))
