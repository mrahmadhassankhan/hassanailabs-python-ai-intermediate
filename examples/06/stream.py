import json
import time


def fake_model_stream(answer):            # a model sends its answer in small pieces
    for word in answer.split():
        time.sleep(0.05)
        yield word + " "


def batches(items, size):                 # read a big dataset a few rows at a time
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


for piece in fake_model_stream("Generators hand out one value at a time."):
    print(piece, end="", flush=True)      # show each piece as soon as it arrives
print()
rows = (json.dumps({"id": i, "prompt": f"question {i}"}) for i in range(1, 8))
for batch in batches(rows, 3):
    print(len(batch), "prompts:", [json.loads(r)["id"] for r in batch])
