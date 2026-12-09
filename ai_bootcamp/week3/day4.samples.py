import pandas as pd  
import numpy as np
df = pd.DataFrame()

df = df.dropna()  # Drop rows with missing values
df = df.fillna(0)  # Fill missing values with 0


print(df);


# create a sample Dataset

data = {
    "Name": ["Alice", "Bob", np.nan, "David"],
    "Age": [25, 30, np.nan, 40],
    "City": ["New York", "Los Angeles", np.nan, "Houston"]
}
df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

df["Age"] = df["Age"].fillna(df["Age"].mean()) # Fill missing Age with mean
df["City"] = df["City"].fillna(df["City"].mode()[0])  # Fill missing City with mode
print("DataFrame after handling missing values:\n", df )