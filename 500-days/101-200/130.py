from contextlib import suppress
with suppress(ZeroDivisionError):
    print("No Error")
print("After block")
