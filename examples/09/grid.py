from itertools import batched, groupby, product

prompts = ["Explain RAG", "Explain embeddings"]
temperatures = [0.0, 0.7, 1.4]
runs = [{"prompt": p, "temperature": t} for p, t in product(prompts, temperatures)]
print(len(runs), "runs, first:", runs[0])                 # every prompt with every temperature

for batch in batched(runs, 4):                            # send 4 requests at a time
    print("batch of", len(batch))

replies = [("Explain RAG", 0.0, "ok"), ("Explain RAG", 1.4, "too wild"), ("Explain embeddings", 0.7, "ok")]
by_prompt = {p: [label for _, _, label in g] for p, g in groupby(sorted(replies), key=lambda r: r[0])}
print(by_prompt)
