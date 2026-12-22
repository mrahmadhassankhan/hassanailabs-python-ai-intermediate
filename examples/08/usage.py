import time


class Usage:
    """Times a block of model calls and adds up the tokens, even if a call fails."""

    def __init__(self, label):
        self.label, self.calls, self.tokens = label, 0, 0

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def record(self, reply):
        self.calls += 1
        self.tokens += reply["usageMetadata"]["totalTokenCount"]

    def __exit__(self, exc_type, exc, tb):
        took = time.perf_counter() - self.start
        status = "failed" if exc_type else "ok"
        print(f"[{self.label}] {self.calls} calls, {self.tokens} tokens, {took:.2f} s, {status}")


def fake_model(prompt):                          # stands in for a real API call
    time.sleep(0.05)
    return {"text": prompt.upper(), "usageMetadata": {"totalTokenCount": len(prompt) // 4 + 10}}


with Usage("summaries") as usage:
    for prompt in ["Summarise lesson 6", "Summarise lesson 7", "Summarise lesson 8"]:
        usage.record(fake_model(prompt))
try:
    with Usage("risky") as usage:
        usage.record(fake_model("first call"))
        raise TimeoutError("the model took too long")
except TimeoutError:
    pass
