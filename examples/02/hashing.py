class Tag:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name


class HashTag(Tag):
    def __hash__(self):                       # equal objects MUST have equal hashes
        return hash(self.name)


print(Tag("ai") == Tag("ai"))
print(len({HashTag("ai"), HashTag("ai"), HashTag("python")}))
print({Tag("ai"), Tag("ai")})
