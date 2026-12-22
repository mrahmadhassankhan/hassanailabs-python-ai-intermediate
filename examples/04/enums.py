from enum import Enum, StrEnum, auto


class Role(StrEnum):                       # members ARE strings
    USER = auto()                          # auto() gives "user"
    MODEL = auto()


class Finish(Enum):
    STOP = 1
    MAX_TOKENS = 2
    SAFETY = 3


print(Role.USER, Role.USER == "user", Role("model"))
print([r.value for r in Role])
reason = Finish["MAX_TOKENS"]              # look up by name, as an API sends it
print(reason, reason.value, reason is Finish.MAX_TOKENS)
