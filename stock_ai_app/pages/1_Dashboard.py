import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()
import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np

# ---------------- AUTH ---------------- #
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.title("📊 AI Market Dashboard")

# ---------------- METRICS ---------------- #
col1, col2, col3, col4 = st.columns(4)

col1.metric("NIFTY 50", "22,145", "+0.85%")
col2.metric("SENSEX", "73,210", "+0.92%")
col3.metric("Market Sentiment", "Bullish 🟢")
col4.metric("Volatility Index", "12.4", "-1.3%")

st.divider()

# ---------------- PRICE TREND ---------------- #
st.subheader("📈 Hybrid Model Prediction")

dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
actual = np.random.normal(3000, 40, 30)
arima = actual + np.random.normal(0, 20, 30)
lstm = actual + np.random.normal(0, 15, 30)

df = pd.DataFrame({
    "Date": dates,
    "Actual": actual,
    "ARIMA": arima,
    "LSTM": lstm
})

fig = px.line(df, x="Date", y=["Actual", "ARIMA", "LSTM"])
st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- SECTOR PERFORMANCE ---------------- #
st.subheader("🏭 Sector Performance")

sector_data = pd.DataFrame({
    "Sector": ["IT", "Banking", "Pharma", "Energy", "FMCG"],
    "Performance": [2.3, 1.8, -0.5, 3.1, 0.9]
})

fig2 = px.bar(sector_data, x="Sector", y="Performance", color="Performance")
st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ---------------- AI RECOMMENDATION ---------------- #
st.subheader("🤖 AI Recommendation")

st.success("STRONG BUY — Hybrid Confidence: 91%")
