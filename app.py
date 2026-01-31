import streamlit as st
import pandas as pd
from utils.preprocessing import clean_review
from utils.predictor import predict_reviews

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Fake Review Detector 🇮🇳",
    page_icon="🕵️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.title {
    font-size: 40px;
    font-weight: 700;
    color: #ff4b4b;
}
.subtitle {
    font-size: 18px;
    color: #555;
}
.box {
    background-color: #f9f9f9;
    padding: 20px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="title">🕵️ Fake Review Detection System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Detect fake Indian product reviews using Machine Learning</div>', unsafe_allow_html=True)

st.divider()

# ---------------- PRODUCT LINK ----------------
st.markdown("### 🔗 Product Link (Optional)")
product_link = st.text_input("Paste Amazon / Flipkart / Zomato product link")

st.divider()

# ---------------- INPUT SECTION ----------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✍️ Paste Reviews")
    review_text = st.text_area(
        "Paste multiple reviews (one per line)",
        height=250
    )

with col2:
    st.markdown("### 📂 Upload CSV")
    uploaded_file = st.file_uploader(
        "CSV must contain a column named `review`",
        type=["csv"]
    )

st.write("")

# ---------------- BUTTON ----------------
if st.button("🚀 Detect Fake Reviews", use_container_width=True):

    reviews = []

    if review_text.strip():
        reviews = review_text.split("\n")

    elif uploaded_file:
        df = pd.read_csv(uploaded_file)
        if "review" not in df.columns:
            st.error("CSV file must contain a column named 'review'")
            st.stop()
        reviews = df["review"].astype(str).tolist()

    else:
        st.warning("Please paste reviews or upload a CSV file")
        st.stop()

    cleaned_reviews = [clean_review(r) for r in reviews]
    predictions = predict_reviews(cleaned_reviews)

    result_df = pd.DataFrame({
        "Review": reviews,
        "Prediction": ["🚨 Fake" if p == 1 else "✅ Genuine" for p in predictions]
    })

    fake_count = sum(predictions)
    genuine_count = len(predictions) - fake_count

    st.divider()

    # ---------------- METRICS ----------------
    st.markdown("### 📊 Summary")
    c1, c2 = st.columns(2)
    c1.metric("🚨 Fake Reviews", fake_count)
    c2.metric("✅ Genuine Reviews", genuine_count)

    st.divider()

    # ---------------- TABLE ----------------
    st.markdown("### 📋 Detailed Results")
    st.dataframe(result_df, use_container_width=True)
