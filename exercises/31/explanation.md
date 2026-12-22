# Exercise 31 explained

- **Measure first.** `time_it` takes the best of several runs, because the computer does other work too. Without a
  number, "faster" is a guess.
- **Profile, then fix the hot spot.** `tottime` is the time spent in the function itself, not counting what it calls.
  The function with the highest `tottime` is usually where a change pays off.
- **The right container.** `in` and `add` on a set take about the same time for ten words or a million (O(1)). A list
  has to look at every item (O(n)), so de-duplicating with a list gets slower and slower as it grows.
- **No Python loop over the rows.** `matrix @ q` does all the dot products in compiled code. That is the change that made
  the lesson's search hundreds of times faster.
- **Threads for waiting.** While one thread waits for a model's answer, others can send their questions. `pool.map`
  returns the answers in the order of the questions, whichever finished first.
