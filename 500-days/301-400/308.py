class Doubler(int):
    def __mul__(self, other):
        return super().__mul__(other * 2)
# Create an instance of Doubler
d = Doubler(3)
# Multiply by another number
result = d * 5
print(result)
