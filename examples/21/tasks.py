import asyncio


async def ask(prompt, seconds):
    print("start", prompt)
    await asyncio.sleep(seconds)
    print("done ", prompt)
    return len(prompt)


async def main():
    slow = asyncio.create_task(ask("long question", 0.3))   # a Task starts running at once, in the background
    fast = asyncio.create_task(ask("hi", 0.1))
    print("both started; main goes on")
    print("results:", await slow, await fast)


asyncio.run(main())
