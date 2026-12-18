def foo(a, b, *args, **kwargs):
    return a + b + sum(args) + sum(kwargs.values())
print(foo(1, 2, 3, 4, x=5, y=6))
