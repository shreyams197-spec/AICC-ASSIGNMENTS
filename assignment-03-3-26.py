import pandas as pd

data = {
    "Study_Hours":[1,2,3,4,5,6,7,8],
    "Marks":[40,45,50,60,65,70,75,85]
}

df = pd.DataFrame(data)

X = df[["Study_Hours"]]
y = df["Marks"]

print(df)


