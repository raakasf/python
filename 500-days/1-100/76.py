from scipy.linalg import eig
import numpy as np

A = np.array([[0, -1], [1, 0]])
eigenvalues, _ = eig(A)
print(eigenvalues)
