# Bonus exercise 6: a token stream with a running count

Write a generator `stream_with_count(pieces)` that receives the pieces of a streamed model reply (strings) and yields
tuples `(piece, total_words_so_far)`. Then write `until_stop(stream, stop_word)`, a generator that passes pieces through
and stops as soon as a piece contains `stop_word` (that piece included).

Try them on `["The ", "answer ", "is ", "42. ", "STOP ", "ignored"]`: printing every pair from
`stream_with_count(until_stop(..., "STOP"))` shows 5 pieces and stops before "ignored".
A solution is in `bonus-solution.py`.
