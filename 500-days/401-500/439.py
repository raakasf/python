def multipliers():
    return [lambda x, i=i: i * x for i in range(4)]
result = [m(2) for m in multipliers()]
print(result)
