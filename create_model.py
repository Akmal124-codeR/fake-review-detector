import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample Indian-style reviews (dummy data)
reviews = [
    "very good product paisa vasool",
    "excellent quality loved it",
    "bakwas product totally fake",
    "worst experience waste of money",
    "nice product works well",
    "fake review cheating customers"
]

labels = [0, 0, 1, 1, 0, 1]  # 0 = Genuine, 1 = Fake

# Create vectorizer & model
vectorizer = TfidfVectorizer(ngram_range=(1,2))
X = vectorizer.fit_transform(reviews)

model = MultinomialNB()
model.fit(X, labels)

# Create model folder
os.makedirs("model", exist_ok=True)

# Save files
pickle.dump(model, open("model/model.pkl", "wb"))
pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))

print("✅ Model and vectorizer created successfully!")
