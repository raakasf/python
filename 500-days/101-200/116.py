class A:
    def show(self):
        return "A"
class B(A):
    pass
print(B().show())
