# Exercise 14 explained

`pyproject.toml` is plain TOML, and Python 3.11+ reads it with `tomllib`, the same way build tools do. Each
`[a.b]` heading is a nested table, so `[project.scripts]` is `data["project"]["scripts"]`.

Versions are compared as tuples of numbers: tuples compare item by item, so `(1, 10) > (1, 9)`. Comparing the strings
would say `"1.10" < "1.9"`, because `"1" < "9"`. pip uses the `packaging` library, which also handles pre-releases
such as `2.0rc1`; this exercise keeps to plain numbers.

`~=` is the "compatible release" operator: `~=1.4` means `>=1.4, ==1.*`. It lets bug-fix and feature releases in, but
not the next major version, which may break your code. That is exactly what semantic versioning promises:
MAJOR for breaking changes, MINOR for new features, PATCH for fixes.

Another way: `from packaging.specifiers import SpecifierSet` and `"1.9" in SpecifierSet("~=1.4")`, which is what you
should use in a real tool.
