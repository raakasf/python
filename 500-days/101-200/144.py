import pandas as pd
data = {"A": [1, 2, 3]}
df = pd.DataFrame(data)
print(df[df["A"] > 1])
