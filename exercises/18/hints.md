# Exercise 18 hints

1. `extract_json`: `re.search(r"```(?:json)?\s*(.*?)\s*```", reply, re.DOTALL)`: the `?` after `.*` makes it stop at
   the FIRST closing fence. If that finds nothing, try `re.search(r"\{.*\}", reply, re.DOTALL)` and use `group(0)`.
2. `parse_usage`: one small pattern per field, such as `r"\bmodel=(?P<model>[\w.-]+)"`, searched separately, so the
   order does not matter. Turn tokens and ms into `int`.
3. `redact`: `re.sub(r"AIza[\w-]{10,}", "[key]", text)`, then `re.sub` with a lambda for emails:
   `r"\b([\w.+-])[\w.+-]*@([\w-]+(?:\.[\w-]+)+)"` keeps the first letter in group 1 and the domain in group 2.
   `sentences`: `re.split(r"(?<=[.!?])\s+", text.strip())`. `dollar_costs`: `re.findall(r"(?<=\$)\d+(?:\.\d+)?", text)`.
