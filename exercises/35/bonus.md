# Bonus exercise 35: re-ingest a changed note

Notes change. Add a `fingerprint` column to `chunks` with the `hashlib.sha256` of each file (lesson 32), and make
`ingest` delete the old chunks of a file whose fingerprint changed before adding the new ones. Files that did not change
cost nothing. Print how many files were new, changed and unchanged.

A solution is in `bonus-solution.py`.
