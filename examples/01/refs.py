import copy

history = [["user", "hi"], ["model", "hello"]]
alias = history                     # a second label on the SAME list
alias.append(["user", "bye"])
print(len(history), alias is history, id(alias) == id(history))

shallow = copy.copy(history)        # a new outer list, the SAME inner lists
deep = copy.deepcopy(history)       # new lists all the way down
history[0][1] = "HI!"
print(shallow[0], shallow is history)
print(deep[0])
print([1, 2] == [1, 2], [1, 2] is [1, 2])   # equal values, different objects
