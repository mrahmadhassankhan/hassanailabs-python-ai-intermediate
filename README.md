# Python for AI: Intermediate

A free course in 36 video lessons. It follows Python for AI: Beginner and goes deep: classes and dunder methods,
inheritance, iterators, generators, async, typing, testing, packaging and more, always with AI work in mind.
Every lesson has an exercise with an automatic check.

## What you need

- **Python 3.12 or newer** (the videos use Python 3.13). Check with `python --version`.
- A code editor. The videos use VS Code.
- The packages in `requirements.txt`, inside a virtual environment (lesson 14 explains every step):

      python -m venv .venv
      .venv\Scripts\activate          (Windows)
      source .venv/bin/activate       (Mac and Linux)
      pip install -r requirements.txt

- You do not need an API key to follow the course. The exercise checks use fake models.

## How an exercise works

Open `exercises/NN/`. Try `starter.py`, run `python check.py`, and compare with `solution.py`. Stuck? Read
`hints.md`, then `explanation.md`. The bonus exercise is in `bonus.md`, with its solution in `bonus-solution.py`.
The code shown in each video is in `examples/NN/`.

## The lessons

| Lesson | Topic | Exercise |
|---|---|---|
| 1 | Python Classes in Depth: property, classmethod, __slots__ | `exercises/01` |
| 2 | Python Dunder Methods: Make Your Class Work Like a List | `exercises/02` |
| 3 | Python Inheritance, ABCs and Composition: Build an AI Agent | `exercises/03` |
| 4 | Python Dataclasses, Enums and NamedTuple for AI Requests | `exercises/04` |
| 5 | Python Type Hints and mypy: Catch Bugs Before They Run | `exercises/05` |
| 6 | Python Generators and Iterators: Stream AI Answers | `exercises/06` |
| 7 | Python Closures and Decorators: @retry for AI API Calls | `exercises/07` |
| 8 | Python Context Managers and with: Track AI Usage Safely | `exercises/08` |
| 9 | Python Comprehensions and itertools: Batch and Group AI Data | `exercises/09` |
| 10 | Python functools and collections: Cache AI Replies | `exercises/10` |
| 11 | Python Exceptions in Depth: Custom Errors for AI APIs | `exercises/11` |
| 12 | Python Logging Tutorial: Log AI Calls, Hide Your API Key | `exercises/12` |
| 13 | Python Modules and Packages: Structure an AI App | `exercises/13` |
| 14 | Python Packaging: pyproject.toml and Your Own Command | `exercises/14` |
| 15 | pytest Tutorial: Fixtures, Parametrize, Mocking an AI API | `exercises/15` |
| 16 | Python Files in Depth: pathlib, JSON Lines, CSV, Bytes | `exercises/16` |
| 17 | Python SQLite Tutorial: Save AI Chat History in a Database | `exercises/17` |
| 18 | Python Regex in Depth: Extract JSON from AI Replies | `exercises/18` |
| 19 | Python httpx Tutorial: Build a Gemini API Client Class | `exercises/19` |
| 20 | Gemini API in Python: JSON Output with responseSchema | `exercises/20` |
| 21 | Python async and await: Three AI Calls at Once with gather | `exercises/21` |
| 22 | Python asyncio: Rate Limits, Retries, Timeouts for AI APIs | `exercises/22` |
| 23 | Stream AI Replies in Python: Server-Sent Events with httpx | `exercises/23` |
| 24 | Python AI Project: Batch Prompt Runner with asyncio | `exercises/24` |
| 25 | NumPy Tutorial for AI: Arrays, Vectors and Softmax | `exercises/25` |
| 26 | pandas Tutorial: Analyse AI API Costs and Tokens | `exercises/26` |
| 27 | Embeddings in Python: Build a Semantic Search with NumPy | `exercises/27` |
| 28 | Build a RAG in Python from Scratch: Answer from Your Notes | `exercises/28` |
| 29 | Python argparse Tutorial: Build an AI Command-Line Tool | `exercises/29` |
| 30 | FastAPI Tutorial: An AI Chat API that Keeps Your Key Safe | `exercises/30` |
| 31 | Python Performance: Profile and Speed Up a Similarity Search | `exercises/31` |
| 32 | Python Security for AI Apps: Prompt Injection and More | `exercises/32` |
| 33 | Python AI Project: Sort Support Tickets with Gemini | `exercises/33` |
| 34 | Build an AI Agent with Tools in Python, Safely | `exercises/34` |
| 35 | Python AI Capstone: A Notes Assistant API with RAG | `exercises/35` |
| 36 | Python AI Capstone: Tests, a Client and the Final Review | `exercises/36` |

Watch the full playlist on the Hassan AI Labs YouTube channel. More free courses: https://hassanailabs.com
