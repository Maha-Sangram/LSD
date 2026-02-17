import streamlit as st
import pandas as pd
import numpy as np
import time
from PIL import Image
import random

# --- PAGE CONFIG ---
st.set_page_config(page_title="CattleGuard AI", page_icon="🐄", layout="wide")

# --- MOCK AI MODEL FUNCTION ---
def analyze_skin_patches(images):
    """
    Simulates a CNN Model (like MobileNetV2) scanning for 
    nodular skin lesions and irregular patches.
    """
    progress_bar = st.progress(0)
    for percent_complete in range(100):
        time.sleep(0.01)
        progress_bar.progress(percent_complete + 1)
    
    # Logic: In a real app, model.predict(images) goes here.
    # We simulate a 'Positive' result if 'lumpy' is in the filename or random.
    score = random.uniform(70, 98)
    return score

# --- MAIN APP INTERFACE ---
st.title("🐄 CattleGuard: IoT & LSD Detection")
st.markdown("---")

# --- SIDEBAR: IoT LIVE MONITORING ---
st.sidebar.header("📡 IoT Belt Status")
st.sidebar.subheader("Cattle ID: #IND-402")

# Simulating real-time data from the belt
mock_temp = 40.2  # Fever threshold is usually >39.5
mock_hr = 92      # High heart rate
battery = 85

st.sidebar.metric("Body Temp", f"{mock_temp} °C", delta="High", delta_color="inverse")
st.sidebar.metric("Heart Rate", f"{mock_hr} BPM", delta="Elevated", delta_color="inverse")
st.sidebar.progress(battery, text=f"Belt Battery: {battery}%")

if mock_temp > 39.5:
    st.sidebar.error("⚠️ ALERT: High Fever detected! Perform Skin Scan.")

# --- TABS FOR APP SECTIONS ---
tab1, tab2, tab3 = st.tabs(["📊 Vital Analytics", "📸 AI Skin Scan", "💊 Remedies & Prevention"])

with tab1:
    st.header("Real-time Health Data")
    # Simulate a graph of temperature over the last 24 hours
    chart_data = pd.DataFrame(
        np.random.randn(20, 1) * 0.5 + 39,
        columns=['Temperature (°C)']
    )
    st.line_chart(chart_data)
    st.info("The IoT belt tracks motion and vitals to predict illness 48 hours before lumps appear.")

with tab2:
    st.header("Lumpy Virus Image Recognition")
    st.write("Upload 2-3 clear photos of the cattle's skin (side view, neck, or affected area).")
    
    uploaded_files = st.file_uploader("Choose Images", accept_multiple_files=True, type=['jpg', 'jpeg', 'png'])
    
    if uploaded_files:
        cols = st.columns(len(uploaded_files))
        for i, file in enumerate(uploaded_files):
            img = Image.open(file)
            cols[i].image(img, caption=f"Uploaded Image {i+1}", use_container_width=True)
        
        if st.button("🔍 Analyze for LSD"):
            with st.spinner("AI is scanning skin nodes..."):
                confidence = analyze_skin_patches(uploaded_files)
                
                if confidence > 80:
                    st.error(f"🚨 RESULT: POSITIVE (Confidence: {confidence:.2f}%)")
                    st.warning("Action Required: Isolate the animal immediately.")
                else:
                    st.success(f"✅ RESULT: NEGATIVE (Confidence: {100-confidence:.2f}%)")

with tab3:
    st.header("Post-Detection Guide")
    
    expander1 = st.expander("💉 Immediate Medical Steps")
    expander1.write("""
    - **Isolate:** Keep the infected cattle in a separate shed.
    - **Fever Control:** Administer paracetamol or Meloxicam as per Vet advice.
    - **Antiseptics:** Clean wounds with Potassium Permanganate solution.
    """)
    
    expander2 = st.expander("🦟 Prevention & Biosecurity")
    expander2.write("""
    - **Vector Control:** LSD spreads via flies/ticks. Use Fly-repellent sprays.
    - **Vaccination:** Vaccinate the rest of the healthy herd immediately.
    - **Disinfection:** Use 2% Virkon S or Sodium Hypochlorite to clean the barn.
    """)

st.markdown("---")
st.caption("Developed for Smart Livestock Management | Powered by Python & IoT")