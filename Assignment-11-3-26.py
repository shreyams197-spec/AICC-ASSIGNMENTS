import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = {
    "Age":[19,21,20,23,31,22,35,23,64,30],
    "Annual_Income":[15,15,16,16,17,17,18,18,19,19],
    "Spending_Score":[39,81,6,77,40,76,6,94,3,72]
}

df = pd.DataFrame(data)

print(df.head())

X = df[["Annual_Income","Spending_Score"]]

kmeans = KMeans(n_clusters=3)

df["Cluster"] = kmeans.fit_predict(X)

print(df)

plt.scatter(df["Annual_Income"],df["Spending_Score"],c=df["Cluster"])
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation using K-Means")
plt.show()