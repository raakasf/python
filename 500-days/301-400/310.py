class MyClass:
    def __init__(self, x):
        self.x = x
p1 = MyClass(1)
p2 = MyClass(2)
p1.x = p2.x
del p2.x
print(p1.x)
