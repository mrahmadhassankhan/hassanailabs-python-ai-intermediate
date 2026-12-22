import asyncio
import time


async def ask(prompt):
    await asyncio.sleep(1)                   # stands for one second of waiting for a model
    return prompt.upper()


async def one_by_one(prompts):
    return [await ask(p) for p in prompts]   # each waits for the one before


async def all_at_once(prompts):
    return await asyncio.gather(*(ask(p) for p in prompts))   # start all, wait for all


for runner in (one_by_one, all_at_once):
    start = time.perf_counter()
    answers = asyncio.run(runner(["hi", "salam", "hello"]))
    print(f"{runner.__name__:11} {time.perf_counter() - start:.1f} s  {answers}")
