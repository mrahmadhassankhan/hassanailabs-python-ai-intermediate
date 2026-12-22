import asyncio


async def worker(name, queue, results):
    while True:
        prompt = await queue.get()                           # wait for the next job
        await asyncio.sleep(0.1)                             # "call the model"
        results.append((name, prompt))
        queue.task_done()                                    # tell the queue this job is finished


async def main():
    queue = asyncio.Queue()
    for i in range(1, 8):
        queue.put_nowait(f"prompt {i}")
    results = []
    workers = [asyncio.create_task(worker(f"w{n}", queue, results)) for n in range(1, 4)]   # a pool of 3 workers
    await queue.join()                                       # wait until every job is done
    for w in workers:
        w.cancel()
    print(len(results), "done by", sorted({name for name, _ in results}))
    print(results[:4])


asyncio.run(main())
