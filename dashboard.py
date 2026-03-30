import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Ride Analytics Dashboard", layout="wide")

st.title("🚖 Ride Fare Analytics Dashboard")

# 🔗 Fetch data from Flask API
performance = pd.DataFrame(
    requests.get("http://127.0.0.1:5000/performance").json()
)

anomalies = pd.DataFrame(
    requests.get("http://127.0.0.1:5000/anomalies").json()
)

# =========================
# 🔥 METRICS
# =========================
col1, col2, col3 = st.columns(3)

col1.metric("Total Drivers", len(performance))
col2.metric("Total Rides", len(anomalies))
col3.metric("High Fare Cases", int(anomalies["high_fare_flag"].sum()))

# =========================
# 📊 DRIVER PERFORMANCE
# =========================
st.subheader("📊 Driver Performance")

col1, col2 = st.columns([2, 1])

with col1:
    st.dataframe(performance, use_container_width=True)

with col2:
    st.bar_chart(
        performance.set_index("driver_id")["total_earnings"]
    )

# =========================
# 🚨 ANOMALY REPORT
# =========================
st.subheader("🚨 Anomaly Report")

col3, col4 = st.columns([2, 1])

with col3:
    st.dataframe(anomalies, use_container_width=True)

with col4:
    st.bar_chart(
        anomalies[["high_fare_flag", "rapid_ride_flag"]].sum()
    )