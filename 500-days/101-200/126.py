import weakref
class A: x = 10
obj = A()
proxy = weakref.proxy(obj)
del obj
print(proxy.x)
