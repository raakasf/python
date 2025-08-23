import torch

matrix = torch.tensor([[4.0, 7.0], [2.0, 6.0]])
norm_value = torch.linalg.norm(matrix)
print("Matrix Norm:", norm_value)
