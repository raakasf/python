class Descriptor:
    def __get__(self, obj, objtype=None):
        return 42


class MyClass:
    attr = Descriptor()


print(MyClass().attr)
