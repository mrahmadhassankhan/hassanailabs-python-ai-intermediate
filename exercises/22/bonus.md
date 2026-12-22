# Bonus exercise 22: a worker pool with a queue

Instead of a semaphore, put 20 prompts into an `asyncio.Queue` and start 4 worker tasks. Each worker takes a prompt with
`await queue.get()`, asks the practice server with your `ask_with_retry`, stores the answer by the prompt's index, and
calls `queue.task_done()`. `await queue.join()` waits for all of them; then cancel the workers. Print how many prompts
each worker handled. Start the practice server first: `python practice/practice_ai.py`.

A solution is in `bonus-solution.py`.
