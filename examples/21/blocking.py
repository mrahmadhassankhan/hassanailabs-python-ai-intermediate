import asyncio
import time


def read_big_file():                         # a normal, blocking function
    time.sleep(0.5)
    return "file read"


async def bad():
    time.sleep(0.5)                          # WRONG in async code: the whole event loop stops
    return "bad"


async def good():
    return await asyncio.to_thread(read_big_file)   # run blocking code in a thread, the loop stays free


async def three(job):
    return await asyncio.gather(job(), job(), job())


for job in (bad, good):
    start = time.perf_counter()
    result = asyncio.run(three(job))[0]
    print(f"{job.__name__:4}: {result} x3 in {time.perf_counter() - start:.1f} s")
