def my_generator():
    value = yield
    print(f"Received: {value}")
gen = my_generator()
next(gen)
gen.send(10)
