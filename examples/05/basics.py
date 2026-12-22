def count_tokens(text: str) -> int:          # text is a str; the result is an int
    return len(text) // 4 + 1


print(count_tokens("How many tokens is this sentence?"))
print(count_tokens(["not", "a", "string"]))   # runs anyway: hints are not checked
