# Exercise 27 explained

An embedding model turns a text into a vector, a list of numbers, so that texts with similar meanings point in similar
directions. Cosine similarity measures the angle between two vectors and ignores their length: 1 means the same
direction, 0 unrelated.

If every vector is normalised to length 1 first, cosine is just the dot product, and one matrix product `docs @ q`
scores the question against every document at once. That is why vector databases store normalised vectors.

The keyword search finds "delivered" but misses "I want my money back", because the FAQ says "refund" and "payment".
The embedding search finds it, because money and refund land in the same direction. Real systems often combine both
(hybrid search, lesson 28).

The practice embedder has 20 hand-made dimensions; Gemini's embedding models have hundreds to thousands, learned from
data, and understand far more. The code is the same: only `embed` changes.
