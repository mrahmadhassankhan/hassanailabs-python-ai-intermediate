# Review: lessons 29 to 32

Answer each question first, then read the answer.

1. What does `action="store_true"` do in argparse?
   **Answer:** it makes a flag: the value is True when the option is given and False when it is not, with no value after it.
2. Why should a command-line tool print problems to stderr and finish with an exit status?
   **Answer:** a pipe or a file then gets only the real output, and scripts can read the status (0 means it worked) instead of the words.
3. What does a Pydantic `BaseModel` parameter give a FastAPI endpoint?
   **Answer:** the JSON body is read and checked before your function runs; bad input gets a 422 answer that names the wrong field.
4. Why does the API key belong on the server and not in a web page or an app?
   **Answer:** anything in a browser or an app can be read by its user; on the server the key stays private, and every call passes through one place you can check, limit and log.
5. Threads or processes: which helps for many model calls, and which for heavy pure Python computing?
   **Answer:** threads (or asyncio) for model calls, because the time is spent waiting; processes for computing, because the GIL lets one thread run Python at a time.
6. In a cProfile report, how is `cumtime` different from `tottime`?
   **Answer:** cumtime includes everything the function calls; tottime is the time in its own code only.
7. What is prompt injection, and what are three defences?
   **Answer:** instructions hidden in data (an email, a page, a document) that the model follows as if you wrote them. Fence untrusted text and say it is data; give the model only the tools it needs, behind an allow-list; validate every reply and every requested action in your code.
8. Why is `json.loads` safe for model output when `eval` and `pickle.loads` are not?
   **Answer:** json.loads only builds data (strings, numbers, lists, dicts); eval runs Python, and pickle.loads can run code chosen by whoever made the data.
