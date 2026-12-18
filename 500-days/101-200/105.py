from sympy import symbols, solve
x = symbols('x')
eq = x**2 - 4
sol = solve(eq, x)
print(sol)
