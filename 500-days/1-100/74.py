from scipy import stats
import numpy as np

data = np.array([1, 2, 2, 3, 4, 4, 4, 5])
mode = stats.mode(data, keepdims=True)
print(mode.mode)
