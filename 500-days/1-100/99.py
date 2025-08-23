from sympy import symbols, diff

x = symbols("x")
f = x**4 + 2 * x**3 - x**2 + 4 * x - 1
second_derivative = diff(f, x, 2)
print(second_derivative)
