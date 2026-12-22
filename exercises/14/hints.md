# Exercise 14 hints

1. `tomllib.loads(text)` gives nested dicts: `data["project"]["name"]`. Tables such as `[project.scripts]` become
   `data["project"]["scripts"]`; use `.get("scripts", {})` because a project may have none.
2. In `parse_requirement`, loop over the three operators and `split(op, 1)` the first one found. `version_tuple` is a
   `tuple` of `int`s made from `v.split(".")`.
3. For `"~="`, the installed version must be at least `wanted`, and its first numbers must equal all of `wanted`
   except the last: `i[:len(w) - 1] == w[:-1]`. For `bump`, split into three ints and rebuild the string.
