import streamlit as st
import pandas as pd

st.set_page_config(page_title="Credit Card Data Pipeline", layout="wide")

st.title("📊 Credit Card Data Pipeline Dashboard")

# Load log file
try:
    with open("data_pipeline.log", "r") as f:
        logs = f.read()
    st.subheader("📜 Pipeline Logs")
    st.text(logs)
except FileNotFoundError:
    st.error("Log file not found. Please ensure data_pipeline.log exists.")

# Display generated plots
st.subheader("📈 Generated Visuals")
st.image("class_distribution.png", caption="Class Distribution")
st.image("correlation_heatmap.png", caption="Correlation Heatmap")

st.info("✅ Dashboard connected successfully with Data Pipeline!")
