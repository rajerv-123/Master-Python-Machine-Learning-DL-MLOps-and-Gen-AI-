import pandas as pd

# load dataset

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

# explore the dataset structure

print("First 5 rows: \n", df.head())
print("Last 5 rows: \n", df.tail())
print("Dataset info: \n", df.info())
print("Dataset description: \n", df.describe())