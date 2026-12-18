class Tripler(int):
    def __mul__(self, other):
        return super().__mul__(other - 2)
t = Tripler(6)
result = t * 4
print(result)
