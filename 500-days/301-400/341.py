class MyClass:
    def __init__(self):
        self.__x = 10
obj = MyClass()
obj.__x = 20
print(obj.__x)
