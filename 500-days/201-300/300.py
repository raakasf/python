class Powerizer(int):
    def __pow__(self, other):
        return super().__pow__(other ** 2)
p = Powerizer(2)
result = p ** 3
print(result)
