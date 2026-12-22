# Exercise 21 explained

A model call spends almost all its time waiting for the network. `async def` functions can pause at each `await` and
let the event loop run something else, so `asyncio.gather` starts all the calls and waits for them together: three
calls of 0.2 s take 0.2 s, not 0.6 s. The answers still come back in the order you passed them.

`asyncio.sleep` pauses only this coroutine; `time.sleep` would freeze the whole loop, and gather would gain nothing.
Code that must block (reading a big file, a library without async) goes into `asyncio.to_thread`, which runs it in a
thread while the loop stays free.

An async generator (`async def` with `yield`) is how streamed replies arrive: each piece needs an `await` before it
exists, and `async for` consumes them. `async with` is the same idea for setup and cleanup, such as opening and closing
an `httpx.AsyncClient`.

Another way for `ask_all`: create tasks with `asyncio.create_task` and await each one; gather is shorter when you want
all the results.
