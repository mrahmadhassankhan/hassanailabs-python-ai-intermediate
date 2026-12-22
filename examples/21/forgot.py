import asyncio


async def ask(prompt):
    await asyncio.sleep(0.1)
    return "answer"


async def main():
    reply = ask("hi")                        # forgot await
    print(reply)


asyncio.run(main())
