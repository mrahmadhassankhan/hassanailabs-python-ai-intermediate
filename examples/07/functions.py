def shout(text):
    return text.upper() + "!"


def whisper(text):
    return text.lower() + "..."


say = shout                                      # a function is an object: give it another name
styles = {"loud": shout, "quiet": whisper}       # store functions in a dict
print(say("hi"), styles["quiet"]("HELLO"))

replies = ["ok", "Sure, here is a long answer", "No"]
print(sorted(replies, key=len))                  # pass a function as an argument
print(list(map(shout, replies)))                 # map: call it on every item
print(list(filter(lambda r: len(r) > 2, replies)))
print([shout(r) for r in replies if len(r) > 2])   # the comprehension version is often clearer
