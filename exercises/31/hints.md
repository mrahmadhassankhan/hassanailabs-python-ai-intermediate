# Exercise 31 hints

1. `time_it`: start with `best = float("inf")`, and in the loop `best = min(best, time.perf_counter() - start)`.
   The fastest run is the fairest: slower runs were disturbed by something else.
2. `hottest`: `profiler = cProfile.Profile()`, `profiler.runcall(fn)`, then
   `stats = pstats.Stats(profiler).get_stats_profile().func_profiles`. It is a dict from function name to a profile
   with `.tottime` and `.file_name`. Use `max(..., key=...)`.
3. `unique_words`: `seen = set()` and `seen.update(text.lower().split())`. `top_k`: `scores = matrix @ q`, divided by
   both norms, then `np.argsort(scores)[::-1][:k].tolist()`. `ask_all`: `list(pool.map(ask, questions))` inside
   `with ThreadPoolExecutor(max_workers=workers) as pool:`.
