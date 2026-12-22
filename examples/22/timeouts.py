import asyncio


async def slow_model():
    await asyncio.sleep(5)
    return "too late"


async def main():
    try:
        async with asyncio.timeout(0.3):                     # the whole block must finish in 0.3 s
            await slow_model()
    except TimeoutError:
        print("asyncio.timeout: TimeoutError")

    try:
        await asyncio.wait_for(slow_model(), timeout=0.3)    # the older way, for one awaitable
    except TimeoutError:
        print("wait_for: TimeoutError")

    task = asyncio.create_task(slow_model())
    await asyncio.sleep(0.1)
    task.cancel()                                            # ask the task to stop
    try:
        await task
    except asyncio.CancelledError:
        print("task cancelled:", task.cancelled())


asyncio.run(main())
