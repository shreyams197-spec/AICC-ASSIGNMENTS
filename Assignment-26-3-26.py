import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

data = {
    "review": [
        "This movie was amazing and fantastic",
        "I hated this movie it was boring",
        "What a great and wonderful experience",
        "Terrible movie waste of time",
        "I really loved the acting and story"
    ],
    "sentiment": [1, 0, 1, 0, 1]  # 1 = Positive, 0 = Negative
}

df = pd.DataFrame(data)

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(df["review"])
y = df["sentiment"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = MultinomialNB()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

new_reviews = [
    "I love this movie",
    "This was the worst film ever",
    "Amazing story and great acting",
    "Not good very boring",
    "Fantastic experience"
]

new_X = vectorizer.transform(new_reviews)
predictions = model.predict(new_X)

for review, pred in zip(new_reviews, predictions):
    if pred == 1:
        print(review, "→ Positive 😊")
    else:
        print(review, "→ Negative 😡")