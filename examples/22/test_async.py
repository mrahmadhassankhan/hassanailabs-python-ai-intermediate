import asyncio


async def double_all(numbers):
    return await asyncio.gather(*(asyncio.sleep(0.01, result=n * 2) for n in numbers))


def test_double_all():                                       # a normal test function ...
    assert asyncio.run(double_all([1, 2, 3])) == [2, 4, 6]   # ... runs the coroutine itself
