# Bonus exercise 6: a token stream with a running count (one solution)


def stream_with_count(pieces):
    words = 0
    for piece in pieces:
        words += len(piece.split())
        yield piece, words


def until_stop(stream, stop_word):
    for piece in stream:
        yield piece
        if stop_word in piece:
            return                      # return inside a generator ends it


reply = ["The ", "answer ", "is ", "42. ", "STOP ", "ignored"]
for piece, total in stream_with_count(until_stop(reply, "STOP")):
    print(repr(piece), total)
