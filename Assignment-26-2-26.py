import pandas as pd

data = {
    "Name": ["Ravi", "Anu", "Ravi", "Kiran", None],
    "Age": [23, None, 23, 25, 22],
    "City": ["Bangalore", "mumbai", "Bangalore ", "Delhi", "mumbai"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

df["Age"].fillna(df["Age"].mean(), inplace=True)

df["Name"].fillna("Unknown", inplace=True)

df = df.drop_duplicates()

df["City"] = df["City"].str.strip().str.lower()
df["Name"] = df["Name"].str.strip()

print("Cleaned Dataset:")
print(df)