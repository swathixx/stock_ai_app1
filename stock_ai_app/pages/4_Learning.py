import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()
import streamlit as st

# ---------------- AUTH CHECK ---------------- #
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.title("📚 Learning Hub")
st.write("Learn stock market concepts, AI trading, and risk management.")

# ---------------- STOCK BASICS ---------------- #
with st.expander("📈 Stock Market Basics"):
    st.markdown("""
    - A stock represents ownership in a company.
    - Stock prices change based on supply and demand.
    - Exchanges: NYSE, NASDAQ, NSE, BSE.
    - Market hours determine when trading happens.
    """)

# ---------------- TECHNICAL ANALYSIS ---------------- #
with st.expander("📊 Technical Analysis"):
    st.markdown("""
    Technical analysis studies price charts.

    Common indicators:
    - Moving Averages (SMA, EMA)
    - RSI (Relative Strength Index)
    - MACD
    - Support & Resistance
    """)

# ---------------- FUNDAMENTAL ANALYSIS ---------------- #
with st.expander("📑 Fundamental Analysis"):
    st.markdown("""
    Fundamental analysis evaluates company health.

    Important metrics:
    - Revenue
    - Net Profit
    - EPS (Earnings Per Share)
    - P/E Ratio
    - Debt to Equity Ratio
    """)

# ---------------- AI IN STOCK PREDICTION ---------------- #
with st.expander("🤖 AI in Stock Prediction"):
    st.markdown("""
    AI models used in stock prediction:

    - ARIMA → Time series statistical model
    - LSTM → Deep learning model for sequential data
    - Hybrid Model → Combines statistical + neural network prediction

    These models analyze past patterns to forecast future prices.
    """)

# ---------------- RISK MANAGEMENT ---------------- #
with st.expander("⚠️ Risk Management"):
    st.markdown("""
    Risk management protects capital.

    - Never invest all money in one stock
    - Use stop-loss
    - Diversify portfolio
    - Avoid emotional trading
    """)

# ---------------- CYBERSECURITY ---------------- #
with st.expander("🔐 Cybersecurity in Trading"):
    st.markdown("""
    Online trading platforms must be secure.

    Security measures:
    - Two-factor authentication (2FA)
    - Encrypted transactions
    - Secure login systems
    - Monitoring suspicious activity
    """)
