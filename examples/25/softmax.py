import numpy as np

words = np.array(["Lahore", "Karachi", "Paris", "pizza"])
logits = np.array([3.2, 2.9, 1.1, -0.5])               # a model's raw scores for the next word


def softmax(x, temperature=1.0):
    z = x / temperature
    z = z - z.max()                                    # subtract the max: same result, no overflow
    e = np.exp(z)
    return e / e.sum()                                 # positive numbers that add up to 1


for t in (1.0, 0.5, 2.0):
    p = softmax(logits, t)
    print(f"temperature {t}: {np.round(p, 3)}  sum={p.sum():.1f}  most likely: {words[np.argmax(p)]}")

rng = np.random.default_rng(7)
print("sampled:", [str(w) for w in rng.choice(words, size=6, p=softmax(logits))])   # pick by probability
print(softmax(np.array([1000.0, 999.0])))              # still works for huge scores
