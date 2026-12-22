# Exercise 13 hints

1. `importlib.import_module("providers.echo")` returns the module object, the same thing `import providers.echo`
   would give you. Build the name with an f-string, then call `module.Provider()` to make an object.
2. Every imported module is a key in the dict `sys.modules`, so `is_loaded` is one `in` test. For `public_names`,
   `hasattr(module, "__all__")` tells you whether the module chose its public names; `dir(module)` lists them all.
3. In `read_env`, loop over `text.splitlines()`, `strip()` each line, `continue` past empty and `#` lines, then
   `key, value = line.split("=", 1)`. In `settings`, `env.get("AI_MODEL", "practice")` and
   `float(env.get("AI_TEMPERATURE", "0.7"))`.
