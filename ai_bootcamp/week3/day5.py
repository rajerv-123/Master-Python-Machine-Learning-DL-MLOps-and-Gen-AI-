import pandas as df

grouped = df.groupby("column_name")

for name, group in grouped:
    print(name)
    print(group)
    
grouped.mean()
grouped.sum()

df.groupby("category_column")["numeric_column"].mean()
df.groupby("category_column")["numeric_column"].agg(["mean", "sum", "count"])


print(df.groupby("category_column")["numeric_column"].agg(["mean", "sum", "count"]))