def outer_function(x):
    def inner_function(y):
        return y + 1
    return inner_function(x) + 1
print(outer_function(5))
