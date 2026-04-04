import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    words = text.split()

    stopwords = ["is", "this", "it"]
    cleaned_words = [word for word in words if word not in stopwords]

    return " ".join(cleaned_words)

# ✅ Define outside function
sample_text = "OMG!!! I love this movie, it is sooo amazing 😍"

# Call function
cleaned = clean_text(sample_text)

print("Original Text:")
print(sample_text)

print("\nCleaned Text:")
print(cleaned)