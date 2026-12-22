# Bonus exercise 8: a rate limiter as a context manager (one solution)
import time


class MinInterval:
    def __init__(self, seconds):
        self.seconds = seconds
        self.last = None
        self.waited = 0.0

    def __enter__(self):
        if self.last is not None:
            missing = self.seconds - (time.perf_counter() - self.last)
            if missing > 0:
                time.sleep(missing)
                self.waited += missing
        self.last = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


limiter = MinInterval(0.1)
start = time.perf_counter()
for i in range(5):
    with limiter:
        pass                                   # a model call would go here
print(f"5 calls in {time.perf_counter() - start:.1f} s, waited {limiter.waited:.1f} s")
