import streamlit as st
import pandas as pd
import time
import requests
import random
from bs4 import BeautifulSoup

from utils.preprocessing import clean_review
from utils.predictor import predict_reviews

st.set_page_config(page_title="Fake Review Detection", layout="wide")

# ---------------- SCRAPING FUNCTION (FREE) ----------------
def fetch_amazon_reviews(product_url, pages=2):
    headers_list = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Mozilla/5.0 (X11; Linux x86_64)"
    ]

    reviews = []

    if "/dp/" not in product_url:
        return reviews

    asin = product_url.split("/dp/")[1][:10]
    base_url = f"https://www.amazon.in/product-reviews/{asin}"

    for page in range(1, pages + 1):
        headers = {
            "User-Agent": random.choice(headers_list),
            "Accept-Language": "en-US,en;q=0.9"
        }

        url = f"{base_url}?pageNumber={page}"
        response = requests.get(url, headers=headers, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")
        blocks = soup.select("span[data-hook='review-body']")

        for b in blocks:
            text = b.get_text(strip=True)
            if text:
                reviews.append(text)

    return reviews


# ---------------- CSS ----------------
st.markdown("""
<style>
h3 { color:#fff !important; font-weight:700 !important; }

input::placeholder, textarea::placeholder {
    color:#d1d5db !important; opacity:1 !important; font-weight:500;
}

input, textarea { color:#f9fafb !important; }

.stApp {
    background: linear-gradient(180deg,#0f172a,#020617);
    overflow-x:hidden; position:relative;
}

/* SMOKE */
.smoke-layer {
    position:fixed; top:0; left:0;
    width:200%; height:200%;
    background-image:url("https://i.ibb.co/3TS4dx5/smoke.png");
    background-size:cover;
    opacity:0.6;
    animation:drift 60s linear infinite;
    z-index:0; pointer-events:none;
}

.smoke-layer:nth-child(2) {
    opacity:0.4; animation-duration:90s; animation-direction:reverse;
}

@keyframes drift {
    0%{transform:translate(0,0) scale(1);}
    50%{transform:translate(-20%,10%) scale(1.05);}
    100%{transform:translate(0,0) scale(1);}
}

[data-testid="stAppViewContainer"] {
    position:relative; z-index:1;
}

.app-title { font-size:42px; font-weight:800; color:white; }
.app-subtitle { font-size:17px; color:#9ca3af; margin-bottom:30px; }

.section {
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(18px);
    padding:28px;
    border-radius:20px;
    border:1px solid rgba(255,255,255,0.15);
    margin-bottom:28px;
}

.stButton > button {
    background: linear-gradient(135deg,#22d3ee,#6366f1);
    color:white; font-size:18px; font-weight:700;
    padding:14px 26px; border-radius:999px;
    border:none;
    box-shadow:0 0 20px rgba(34,211,238,0.8),
               0 0 40px rgba(99,102,241,0.6);
    transition:all 0.25s ease-in-out;
}

.stButton > button:hover {
    transform:scale(1.06);
    box-shadow:0 0 30px rgba(34,211,238,1),
               0 0 70px rgba(99,102,241,0.9);
}
</style>
""", unsafe_allow_html=True)

# Smoke layers
st.markdown('<div class="smoke-layer"></div><div class="smoke-layer"></div>', unsafe_allow_html=True)

# ---------------- UI ----------------
st.markdown('<div class="app-title">Fake Review Detection</div>', unsafe_allow_html=True)
st.markdown('<div class="app-subtitle">AI system for detecting fake product reviews</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="section">', unsafe_allow_html=True)
    st.markdown("### Product Link (Amazon)")
    product_link = st.text_input("Paste Amazon product link (dp/ASIN)")
    st.markdown('</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="section">', unsafe_allow_html=True)
    st.markdown("### Paste Reviews (Optional)")
    review_text = st.text_area("One review per line", height=260)
    st.markdown('</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="section">', unsafe_allow_html=True)

    if st.button("Analyze Reviews"):

        with st.spinner("Analyzing reviews…"):
            time.sleep(1)

        # AUTO SCRAPE FIRST
        if product_link.strip():
            reviews = fetch_amazon_reviews(product_link)

            if not reviews:
                st.error("❌ Could not fetch reviews (Amazon blocked request)")
                st.stop()

        else:
            if not review_text.strip():
                st.warning("Paste reviews or provide an Amazon link")
                st.stop()
            reviews = review_text.split("\n")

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

        if genuine_count > fake_count:
            st.success("✅ YES, YOU CAN BUY THIS PRODUCT")
        else:
            st.error("❌ NOT RECOMMENDED – TOO MANY FAKE REVIEWS")

        st.markdown("### Detailed Results")
        st.dataframe(result_df, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)





