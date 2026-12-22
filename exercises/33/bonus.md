# Bonus exercise 33: a human in the loop

Add a `review` step to the lesson's `triage.py`: `python triage.py tickets.csv --review` lists every ticket with
`needs_review = 1`, shows its text, and asks the person to type one of the labels (or press Enter to skip). Save the
person's label with confidence 1.0 and `needs_review = 0`, and add a column `by` that says `model` or `person`.

A solution is in `bonus-solution.py`.
