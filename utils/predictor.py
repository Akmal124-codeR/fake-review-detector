import pickle
import streamlit as st

@st.cache_resource
def load_model():
    model = pickle.load(open("model/model.pkl", "rb"))
    vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))
    return model, vectorizer

model, vectorizer = load_model()

def predict_reviews(cleaned_reviews):
    vectors = vectorizer.transform(cleaned_reviews)
    predictions = model.predict(vectors)
    return predictions
