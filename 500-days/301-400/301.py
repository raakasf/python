class Decrementer(int):
    def __sub__(self, other):
        return super().__sub__(other - 1)
d = Decrementer(5)
result = d - 3
print(result)
