documents = [
    "I love machine learning and AI",
    "AI and machine learning are the future",
    "I enjoy learning new technologies",
    "Machine learning is fun and exciting",
    "AI is transforming the world"
]

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(documents)

feature_names = vectorizer.get_feature_names_out()

tfidf_df = pd.DataFrame(X.toarray(), columns=feature_names)

print(tfidf_df)


for i, doc in enumerate(tfidf_df.values):
    print(f"\nDocument {i+1} Top Words:")
    
    sorted_indices = doc.argsort()[::-1]  # sort descending
    
    for idx in sorted_indices[:3]:  # top 3 words
        print(feature_names[idx], ":", round(doc[idx], 3))