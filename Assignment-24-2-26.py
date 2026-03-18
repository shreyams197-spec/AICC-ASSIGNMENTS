import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)

print("Top 5 Rows:")
print(df.head())

max_values = df.max()
highest_column = max_values.idxmax()

print("\nColumn with Highest Maximum Value:", highest_column)
print("Maximum Value:", max_values.max())
print("\nMissing Values in Each Column:")
print(df.isnull().sum())

