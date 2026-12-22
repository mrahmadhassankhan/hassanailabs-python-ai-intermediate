import asyncio


async def ask(prompt):                       # async def: calling it gives a coroutine, it does not run yet
    await asyncio.sleep(0.5)                 # await: wait here, and let other work run meanwhile
    return f"answer to {prompt!r}"


c = ask("hi")
print(type(c).__name__)                      # a coroutine object, nothing has run
print(asyncio.run(c))                        # asyncio.run starts the event loop and runs it to the end
