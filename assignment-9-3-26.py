import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "Area": [1000, 1500, 2000, 2500, 3000],
    "Bedrooms": [2, 3, 3, 4, 4],
    "Price": [200000, 300000, 400000, 500000, 600000]
}

df = pd.DataFrame(data)
print(df)

X = df[["Area", "Bedrooms"]]   # Features
y = df["Price"]                # Label

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[2200, 3]])
print("Predicted House Price:", prediction)

