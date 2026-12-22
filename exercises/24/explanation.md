# Exercise 24 explained

This is the core of project 1, and every lesson from 21 to 24 is in it. `run_one` is async because it waits for the
network; a shared `Semaphore` keeps the number of calls at once under control; retries handle the errors that can go
away; and each result records its own time, so you can see which prompts are slow.

A failed call becomes a result with `answer: None` and an error name instead of an exception. In a batch of a thousand
prompts, one failure must not throw away 999 answers; the summary then shows how many failed, and you can re-run just
those.

`load_prompts` reports the line number of a bad row, because "KeyError: 'prompt'" in a file of a thousand lines tells
you nothing. Good tools fail early with a message that says where.

Another way to run the batch: a queue and a fixed pool of workers, which also lets you add prompts while it runs.
