class Meta(type):
    def __init__(cls, name, bases, dct):
        print("Initializing:", name)
class A(metaclass=Meta):
    pass
