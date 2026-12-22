# Bonus exercise 16: compare two prompt versions

Make two JSONL files of results, `results-v1.jsonl` and `results-v2.jsonl`, each with `id`, `got` and `ok` for the
same cases (two prompt versions run on one evaluation set). Write `compare(a, b)` that prints the score of each, and
lists the ids that were right in v1 but wrong in v2 (regressions). Save the results compressed with `gzip.open(...,
"wt")` and read them back with `"rt"`.

A solution is in `bonus-solution.py`.
