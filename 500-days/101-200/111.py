class Descriptor:
    def __get__(self, obj, objtype=None): return 42
class Test:
    value = Descriptor()
t = Test()
print(t.value)
