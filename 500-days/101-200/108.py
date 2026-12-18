from sympy import symbols, expand
x = symbols('x')
expr = (x + 1) * (x - 1)
print(expand(expr))
