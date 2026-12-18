def decorator(cls):
    cls.value = 42
    return cls
@decorator
class Test:
    pass
print(Test.value)
