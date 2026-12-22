# Review: lessons 13 to 16

Answer each question first, then read the answer.

1. You import the same module twice. How many times does its code run, and why?
   **Answer:** once. The module object is kept in `sys.modules`, and the second import returns it.
2. What does `~=1.4` allow?
   **Answer:** 1.4 and every later 1.x version, but not 2.0: the compatible release operator.
3. Why do tests of AI code use a mock instead of the real API?
   **Answer:** no key, no internet, no cost, and the same answer every run; the tests check your code around the model.
4. Why is JSON Lines a good format for an evaluation set?
   **Answer:** one object per line: read it line by line, append to it, and one bad line breaks only itself.
5. Why write a file to a temporary name and then `os.replace` it?
   **Answer:** the swap is one step, so a crash never leaves a half-written file.
