x = {i: i ** 2 for i in range(3)}
y = x.keys()
x[3] = 9
print(list(y))
