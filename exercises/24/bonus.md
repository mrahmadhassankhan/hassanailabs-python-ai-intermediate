# Bonus exercise 24: re-run only the failures

Extend the runner from the lesson (`examples/24/runner.py`) with an option `--retry-failed results.jsonl`: read the
previous results, run only the rows whose `answer` is null, and write a merged results file where every answered row is
kept. Print how many were re-run and how many are still failing.

A solution is in `bonus-solution.py` (it reuses `load_prompts`, `run_batch` and `summarise` from `solution.py`).
