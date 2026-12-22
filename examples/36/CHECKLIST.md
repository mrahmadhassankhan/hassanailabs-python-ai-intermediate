# Security checklist for the notes assistant

- [x] The API key is read from the environment on the server (`config.py`); `.env` is in `.gitignore`.
- [x] No endpoint, log line or error message contains the key; `repr=False` keeps it out of `print(settings)`.
- [x] Every request body is a Pydantic model with limits: the session is short safe characters, the question at most 1000 characters.
- [x] SQL uses placeholders only (`db.py`, `ingest.py`).
- [x] Notes are fenced as numbered context, and the system instruction says they are notes, not instructions.
- [x] The model has no tools in this app: it can only write text.
- [x] The model is called only when retrieval finds notes above the threshold.
- [x] Model errors become 502 or 503 with a short message; the details go to the log.
- [x] Logs record the session, the number of chunks and the time, never the question text.
- [ ] Before going public: add a request limit per client, and HTTPS in front of uvicorn.
