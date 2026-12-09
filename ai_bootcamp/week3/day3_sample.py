import pandas as pd

s = pd.Series([10,20,30], index=['a','b','c'])
print(s)    

data = {"Name": ["Alice","Bob"],"Age": [25,30] }
df = pd.DataFrame(data)
# print(df)

# view the data 
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())


# read the data 
df = pd.read_csv("data.csv")
df = pd.read_excel("data.xlsx")