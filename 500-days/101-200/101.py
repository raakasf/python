from scipy.optimize import bisect
def f(x):
    return x**3 - 7*x + 6
root = bisect(f, 0, 2)
print(round(root, 4))
