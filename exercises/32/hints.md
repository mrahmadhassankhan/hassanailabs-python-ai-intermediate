# Exercise 32 hints

1. `fence`: check `len(text) > limit` first. `re.sub(r"</?untrusted>", "", text)` removes both tags.
2. `allowed_action`: `name in allow`, then `set(args) == set(allow[name])`, then
   `all(isinstance(args[k], allow[name][k]) for k in args)`.
3. `parse_reply`: `json.loads` inside `try` / `except json.JSONDecodeError`. Check `isinstance(data, dict)` before
   `data.get(...)`, and `isinstance(confidence, (int, float))` before comparing it.
4. `safe_path`: resolve both the base and `base / name`, then `path.is_relative_to(base)`. `new_token`:
   `secrets.token_urlsafe(32)`. `token_ok`: `secrets.compare_digest(given.encode(), expected.encode())`.
