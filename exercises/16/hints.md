# Exercise 16 hints

1. `Path(path).parent.mkdir(parents=True, exist_ok=True)`, then open with `encoding="utf-8"` and write
   `json.dumps(row, ensure_ascii=False) + "\n"` for each row. `read_jsonl` is one list comprehension over the open
   file with `if line.strip()`.
2. `score`: read the cases, then `sum(model(case["prompt"]) == case["expected"] for case in cases)`: `True` counts
   as 1. `find_files`: `Path(folder).rglob("*")`, keep files whose `.suffix` matches, and turn each into
   `p.relative_to(folder).as_posix()` before you sort.
3. `save_report`: `fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")`, then
   `with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:` and a `csv.DictWriter` with
   `fieldnames=list(rows[0])`. After the `with` block, `os.replace(tmp, path)`.
