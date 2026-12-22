# Exercise 16 explained

JSON Lines is the usual format for AI datasets: evaluation sets, fine-tuning data, logs of model calls. Each line is a
complete JSON object, so a file can be read one line at a time (millions of rows, little memory), appended to
without rewriting it, and a broken line breaks only itself. `ensure_ascii=False` keeps Urdu and other languages readable
in the file instead of `\u0627`-style escapes.

`score` is the smallest possible evaluation loop: the same cases, run against a model, give a number you can compare
after every prompt change. That is how AI teams know a change made things better and not just different.

`rglob("*")` walks every subfolder; `relative_to(...).as_posix()` gives the same text on Windows and Linux, which keeps
reports and tests stable.

Writing to a temporary file and then `os.replace` is atomic on one disk: a reader sees the old report or the new one,
never half a file, even if the program crashes mid-write. Another way: write `report.csv.tmp` by name and
`Path.replace` it; `mkstemp` avoids clashing with another program doing the same.
