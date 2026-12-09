import pandas as pd
import numpy as np

df1 = pd.DataFrame({
    "Id": [1, 2, 3, 4],
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40]
    
})

df2 = pd.DataFrame({
    "Id": [3, 4, 5, 6],
    "Name": ["Charlie", "David", "Eve", "Frank"],
    "Age": [35, 40, 45, 50]
})

print("DataFrame 1:\n", df1)
print("DataFrame 2:\n", df2)


merged = pd.merge(df1,df2 , how="inner" , on="Id")
print("Merged DataFrame:\n", merged)