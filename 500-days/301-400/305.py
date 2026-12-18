class Doubler(int):
    def __mul__(self, other):
        return super().__mul__(other + 3)
d = Doubler(3)
result = d * 5
print(result)
