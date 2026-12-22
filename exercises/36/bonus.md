# Bonus exercise 36: your own next step

The capstone works. Make it yours, with one of these:

1. **Your real notes.** Put your own Markdown notes in `notes/`, set `GEMINI_API_KEY` and `AI_BASE_URL` for the real
   Gemini API, ingest, and ask. Write down three questions where the answer was right and one where retrieval failed.
2. **An `add` command** in the client that sends a new note to a new `POST /notes` endpoint, which chunks, embeds and
   stores it at once. Write the test first.
3. **An eval.** Ten questions with the file each answer should come from, and a script that prints the hit rate of
   `/ask` (lesson 28).

`bonus-solution.py` shows option 3 against the lesson's app and a fake model.
