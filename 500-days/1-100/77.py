import statsmodels.api as sm
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([3, 6, 9, 12, 15])
X = sm.add_constant(x)
model = sm.OLS(y, X).fit()
print(model.params[1])
