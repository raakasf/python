import statsmodels.api as sm
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])
model = sm.OLS(y, sm.add_constant(x)).fit()
print(model.params[1])
