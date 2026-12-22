model = "practice"                       # G: global, the module level


def outer():
    temperature = 0.7                    # E: enclosing, for the inner function

    def inner():
        top_k = 40                       # L: local
        return model, temperature, top_k, len("abc")   # B: built-in (len)
    return inner()


print(outer())

calls = 0


def count_global():
    global calls                         # change the module's variable (rarely a good idea)
    calls += 1


def make_counter():
    count = 0

    def counter():
        nonlocal count                   # change the ENCLOSING function's variable
        count += 1
        return count
    return counter                       # return the inner function: a closure


count_global()
tick = make_counter()
print(calls, tick(), tick(), tick())
print(tick.__closure__[0].cell_contents)   # the closure keeps count alive
