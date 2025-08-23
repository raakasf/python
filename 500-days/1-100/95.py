import torch.nn as nn

relu = nn.ReLU()
print(relu(torch.tensor([-2.0, 0.0, 3.0])))
