def averager():
    """A classic coroutine: you send values IN, and it yields the running average."""
    total, count, average = 0.0, 0, None
    while True:
        value = yield average            # pause here; send() puts a value in
        total += value
        count += 1
        average = total / count


latency = averager()
next(latency)                            # start it: run to the first yield
for ms in [120, 80, 100]:
    print("average:", latency.send(ms))
latency.close()                          # stop it for good
