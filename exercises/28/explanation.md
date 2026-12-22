# Exercise 28 explained

RAG, retrieval augmented generation, lets a model answer from YOUR documents without training it: split them into
chunks, embed every chunk once (the index), and for each question retrieve the closest chunks and put them in the
prompt. The model then reads the facts it needs, right next to the question.

Chunking decides what the model sees. Paragraphs keep ideas whole; fixed sizes with an overlap make sure a sentence cut
at a border still appears whole in the next chunk. Sources travel with every chunk, so the answer can cite them and a
user can check them.

The threshold is the honest part: when nothing is similar enough, say "I don't know" instead of letting the model guess
from unrelated text. And the instruction "answer only from the context" plus numbered chunks makes the answer easy to
verify.

Another way to store the index: a vector database (for example SQLite with a vector extension, or a hosted one). For a
few thousand chunks, a NumPy array like this one is fast enough.
