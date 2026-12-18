class MyClass:
    @classmethod
    def hello(cls):
        print(f"Hello from {cls.__name__}")

MyClass.hello()
