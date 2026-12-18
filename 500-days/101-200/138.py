import itertools
data = [1, 2, 3, 4, 5]
result = itertools.islice(data, 2, 4)
print(list(result))
