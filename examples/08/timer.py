import time


class Timer:
    def __enter__(self):                        # runs at the start of the with block
        self.start = time.perf_counter()
        return self                             # this becomes the "as t" variable

    def __exit__(self, exc_type, exc, tb):      # ALWAYS runs at the end, even after an error
        self.seconds = time.perf_counter() - self.start
        print(f"block took {self.seconds:.2f} s, error: {exc_type.__name__ if exc_type else None}")
        return False                            # False: let any error continue (True would swallow it)


with Timer() as t:
    time.sleep(0.1)
try:
    with Timer():
        raise ValueError("model reply was not JSON")
except ValueError as e:
    print("the error still reached us:", e)
