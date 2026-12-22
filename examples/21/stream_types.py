import asyncio


async def tokens(text):                      # an async generator: async def with yield
    for word in text.split():
        await asyncio.sleep(0.05)            # a piece arrives from the network
        yield word


class Session:
    """An async context manager: async with runs __aenter__ and __aexit__."""

    async def __aenter__(self):
        print("open connection")
        return self

    async def __aexit__(self, *exc):
        print("close connection")


async def main():
    async with Session():
        async for word in tokens("Python makes async simple"):   # async for: await each item
            print(word, end=" ", flush=True)
        print()


asyncio.run(main())
