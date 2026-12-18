class Quadrupler(int):
    def __mul__(self, other):
        return super().__mul__(other + 4)
q = Quadrupler(5)
result = q * 3
print(result)
