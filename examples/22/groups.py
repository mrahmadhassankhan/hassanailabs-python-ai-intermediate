import asyncio


async def ask(name, seconds, fail=False):
    await asyncio.sleep(seconds)
    if fail:
        raise ValueError(f"{name} failed")
    return name


async def main():
    results = await asyncio.gather(ask("a", 0.1), ask("b", 0.2, fail=True), ask("c", 0.1), return_exceptions=True)
    print("gather:", results)                                # errors come back as values

    for next_done in asyncio.as_completed([ask("slow", 0.3), ask("fast", 0.1), ask("medium", 0.2)]):
        print("as_completed:", await next_done)              # in the order they finish

    try:
        async with asyncio.TaskGroup() as tg:                # all or nothing: one error cancels the rest
            tg.create_task(ask("x", 0.1))
            tg.create_task(ask("y", 0.05, fail=True))
            tg.create_task(ask("z", 1.0))
    except* ValueError as group:
        print("TaskGroup:", [str(e) for e in group.exceptions])


asyncio.run(main())
