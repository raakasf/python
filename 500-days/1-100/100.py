from sympy import symbols, diff

x = symbols("x")
f = x**3 + 5 * x**2 - 2 * x + 7
derivative = diff(f, x).subs(x, 3)
print(derivative)
