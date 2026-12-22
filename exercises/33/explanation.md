# Exercise 33 explained

- **Clean before you pay.** Empty and duplicate tickets are removed before any model call, so you never pay twice for
  the same ticket.
- **JSON mode plus validation.** JSON mode asks the model for JSON, and `Triage` checks it: a label from the list and a
  confidence from 0 to 1. A reply that does not validate becomes `None`, which is stored as "other" with confidence 0
  and marked for review. The program never guesses.
- **`INSERT OR REPLACE` with a primary key.** Running the pipeline again updates a ticket instead of adding it twice,
  and the lesson's version skips tickets that are already in the table.
- **The report is a pandas groupby** over the database, so a person sees in one table where the tickets are and how
  many need a human.
