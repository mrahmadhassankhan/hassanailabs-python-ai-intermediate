import time
from functools import cached_property, lru_cache


@lru_cache(maxsize=256)                       # remember the last 256 different calls
def slow_model(prompt):
    time.sleep(0.2)                           # pretend the model is slow
    return f"answer to {prompt}"


for prompt in ["hi", "what is RAG?", "hi", "hi"]:
    start = time.perf_counter()
    slow_model(prompt)
    print(f"{prompt!r:15} {time.perf_counter() - start:.2f} s")
print(slow_model.cache_info())                # hits, misses, maxsize, currsize
slow_model.cache_clear()


class Document:
    def __init__(self, text):
        self.text = text

    @cached_property                          # computed on first use, then stored on the object
    def tokens(self):
        print("  (counting tokens once)")
        return len(self.text.split())


doc = Document("Caching saves time and money on model calls")
print(doc.tokens, doc.tokens)
