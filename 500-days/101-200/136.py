class Meta(type):
    pass
class MyClass(metaclass=Meta):
    pass
print(type(MyClass))
