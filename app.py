import streamlit as st
import pandas as pd
import time
from utils.preprocessing import clean_review
from utils.predictor import predict_reviews

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Fake Review Detection", layout="wide")

# ---------------- APPLE MUSIC STYLE CSS ----------------
st.markdown("""
<style>
/* BACKGROUND */
.stApp {
    background: linear-gradient(180deg, #0f172a, #020617);
    overflow-x: hidden;
    position: relative;
}

/* Smoke layers */
.smoke-layer {
    position: fixed;
    top: 0;
    left: 0;
    width: 200%;
    height: 200%;
    background-image: url("https://i.ibb.co/3TS4dx5/smoke.png");
    background-size: cover;
    background-repeat: repeat;
    opacity: 0.6;
    animation: drift 60s linear infinite;
    z-index: -1;
    pointer-events: none;
}
.smoke-layer:nth-child(2) {
    opacity: 0.4;
    animation: drift 90s linear infinite reverse;
}
@keyframes drift {
    0% { transform: translate(0,0) scale(1); }
    50% { transform: translate(-20%, 10%) scale(1.05); }
    100% { transform: translate(0,0) scale(1); }
}

/* Fade animation */
@keyframes appleFade {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Title */
.app-title {
    font-size: 42px;
    font-weight: 800;
    color: white;
    animation: appleFade 1.4s ease-out forwards;
}
.app-subtitle {
    font-size: 17px;
    color: #9ca3af;
    margin-bottom: 30px;
    animation: appleFade 1.6s ease-out forwards;
}

/* Glass card */
.section {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    padding: 28px;
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 28px;
    box-shadow: 0 20px 50px rgba(0,0,0,0.4);
    position: relative;
    z-index: 10;
}

/* Glow button */
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #22d3ee);
    color: white;
    font-size: 17px;
    font-weight: 600;
    padding: 14px;
    border-radius: 16px;
    border: none;
    box-shadow: 0 0 20px rgba(99,102,241,0.7);
    transition: all 0.2s ease-in-out;
}
.stButton > button:hover {
    transform: scale(1.03);
    box-shadow: 0 0 40px rgba(34,211,238,0.9);
}

/* Music visualizer */
.wave-container {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 180px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 0;
    z-index: -1;
    pointer-events: none;
}
.bar {
    width: 6px;
    background: linear-gradient(to top, #ff2d55, #6c5ce7, #22d3ee);
    animation: bounce 1s infinite ease-in-out;
    border-radius: 3px;
}
.bar:nth-child(1) { animation-delay: 0s; }
.bar:nth-child(2) { animation-delay: 0.1s; }
.bar:nth-child(3) { animation-delay: 0.2s; }
.bar:nth-child(4) { animation-delay: 0.3s; }
.bar:nth-child(5) { animation-delay: 0.4s; }
.bar:nth-child(6) { animation-delay: 0.5s; }
.bar:nth-child(7) { animation-delay: 0.6s; }
.bar:nth-child(8) { animation-delay: 0.7s; }
.bar:nth-child(9) { animation-delay: 0.8s; }
.bar:nth-child(10){ animation-delay: 0.9s; }
@keyframes bounce { 0%,100%{height:20px;} 50%{height:120px;} }

/* Keep Streamlit widgets clickable */
[data-testid="stAppViewContainer"] { z-index: 1000; position: relative; }
</style>
""", unsafe_allow_html=True)



# ---------------- HEADER ----------------
st.markdown('<div class="app-title">Fake Review Detection</div>', unsafe_allow_html=True)
st.markdown('<div class="app-subtitle">AI system for detecting fake product reviews</div>', unsafe_allow_html=True)

# ---------------- PRODUCT LINK ----------------
with st.container():
    st.markdown('<div class="section">', unsafe_allow_html=True)
    st.markdown("### Product Link (Optional)")
    product_link = st.text_input("Paste Amazon / Flipkart / Zomato product link")
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- INPUT SECTION ----------------
with st.container():
    st.markdown('<div class="section">', unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Paste Reviews")
        review_text = st.text_area("One review per line", height=220)

    with col2:
        st.markdown("### Upload CSV")
        uploaded_file = st.file_uploader("CSV must contain a column named `review`", type=["csv"])
    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- BUTTON & LOGIC ----------------
with st.container():
    st.markdown('<div class="section">', unsafe_allow_html=True)
    if st.button("Analyze Reviews"):

        with st.spinner("Analyzing reviews…"):
            time.sleep(1.2)

        reviews = []

        if review_text.strip():
            reviews = review_text.split("\n")
        elif uploaded_file:
            df = pd.read_csv(uploaded_file)
            if "review" not in df.columns:
                st.error("CSV must contain a column named 'review'")
                st.stop()
            reviews = df["review"].astype(str).tolist()
        else:
            st.warning("Please paste reviews or upload a CSV file")
            st.stop()

        cleaned_reviews = [clean_review(r) for r in reviews]
        predictions = predict_reviews(cleaned_reviews)

        result_df = pd.DataFrame({
            "Review": reviews,
            "Prediction": ["Fake" if p == 1 else "Genuine" for p in predictions]
        })

        fake_count = sum(predictions)
        genuine_count = len(predictions) - fake_count

        st.markdown("### Summary")
        c1, c2 = st.columns(2)
        c1.metric("Fake Reviews", fake_count)
        c2.metric("Genuine Reviews", genuine_count)

        st.markdown("### Detailed Results")
        st.dataframe(result_df, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)



