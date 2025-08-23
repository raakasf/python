from scipy import integrate

f = lambda x: x**2
result, error = integrate.quad(f, 0, 2)
print(result)
