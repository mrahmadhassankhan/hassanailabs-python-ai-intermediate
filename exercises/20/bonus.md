# Bonus exercise 20: the same request with your real key

Get a free key in Google AI Studio (aistudio.google.com, "Get API key"), put it in `GEMINI_API_KEY` (never in the
code), and run your `build_request` against the real API: set `AI_BASE_URL` to nothing so the code uses
`https://generativelanguage.googleapis.com`, and the model to `gemini-2.5-flash`. Compare `countTokens` with the
`usageMetadata` of the answer, then try `temperature` 0 and 1 three times each and see which answers change.

A solution is in `bonus-solution.py`. It runs against the practice server when `AI_BASE_URL` is set.
