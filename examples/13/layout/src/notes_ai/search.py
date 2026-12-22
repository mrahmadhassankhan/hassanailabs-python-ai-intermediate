def search(notes, word):
    return [n for n in notes if word.lower() in n.lower()]
