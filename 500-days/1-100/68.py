def gen():
    i = 0
    while True:
        yield i
        i += 1


g = gen()
print(next(g), next(g), next(g))
