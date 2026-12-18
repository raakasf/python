from scipy.stats import poisson
lambda_value = 4
x = 2
prob = poisson.pmf(x, lambda_value)
print(round(prob, 4))
