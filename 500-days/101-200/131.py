from contextlib import suppress
with suppress(FileNotFoundError):
    open("non_existent.txt")
print("After with block")
