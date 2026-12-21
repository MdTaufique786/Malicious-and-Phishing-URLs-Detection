import streamlit as st
import joblib
import os
from feature_extraction import URLFeatureExtractor
import pandas as pd
import datetime

# Page Configuration
st.set_page_config(
    page_title="Phishing URL Detector",
    page_icon="🛡️",
    layout="centered"
)

# Load Model
@st.cache_resource
def load_model():
    model_path = 'model/phishing_model.pkl'
    if os.path.exists(model_path):
        return joblib.load(model_path)
    return None

model = load_model()
extractor = URLFeatureExtractor()

# UI Design
st.title("🛡️ Malicious & Phishing URL Detection")
st.markdown("AI-Powered Cybersecurity Dashboard to identify Safe vs Phishing/Malicious URLs.")
st.write("---")

# Session state for history
if 'history' not in st.session_state:
    st.session_state.history = []

# URL Input Box
url_input = st.text_input("🔗 Enter Website URL to Scan:", placeholder="https://example.com")

if st.button("Scan URL", type="primary"):
    if not url_input.strip():
        st.warning("⚠️ Please enter a valid URL.")
    elif model is None:
        st.error("🚨 Model not found! Please run `train_model.py` first.")
    else:
        with st.spinner("Analyzing URL features..."):
            # Extract features & Predict
            features = extractor.extract(url_input)
            features_df = pd.DataFrame([features])
            
            prediction = model.predict(features_df)[0]
            probability = model.predict_proba(features_df)[0][prediction] * 100

            # Result Display
            st.write("### Scan Result:")
            if prediction == 1:
                st.error(f"🚨 **MALICIOUS / PHISHING DETECTED!** (Confidence: {probability:.2f}%)")
                st.markdown("⚠️ *Warning: This website shows signs of phishing or malicious patterns. Do not enter personal credentials!*")
            else:
                st.success(f"✅ **SAFE URL** (Confidence: {probability:.2f}%)")
                st.markdown("👍 *This URL appears to be legitimate based on feature analysis.*")

            # Add to history
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            verdict = "Malicious" if prediction == 1 else "Safe"
            st.session_state.history.insert(0, {
                "Time": timestamp,
                "URL": url_input,
                "Verdict": verdict,
                "Confidence": f"{probability:.2f}%"
            })

# History Section
if st.session_state.history:
    st.write("---")
    st.subheader("📜 Recent Scan History")
    history_df = pd.DataFrame(st.session_state.history)
    st.dataframe(history_df, use_container_width=True)

# Sidebar Info
with st.sidebar:
    st.header("About Project")
    st.info(
        "This tool uses Machine Learning (Random Forest) "
        "and Heuristic Feature Extraction to detect malicious "
        "and phishing URLs in real-time."
    )
    st.markdown("---")
    st.caption("Cybersecurity Academic Project")