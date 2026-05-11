import streamlit as st
import plotly.graph_objects as go
from models.hybrid_model import train_hybrid

# ---------------- AUTH ---------------- #
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.title("📈 Hybrid Stock Analysis (ARIMA + LSTM)")

ticker = st.text_input("Enter Stock Ticker", "AAPL")

if st.button("Analyze Stock"):

    data, arima_forecast, lstm_forecast, hybrid_forecast = train_hybrid(ticker)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['Close'],
        mode='lines',
        name='Actual Price'
    ))

    fig.add_trace(go.Scatter(
        x=arima_forecast.index,
        y=arima_forecast,
        mode='lines',
        name='ARIMA Forecast'
    ))

    fig.add_trace(go.Scatter(
        x=lstm_forecast.index,
        y=lstm_forecast,
        mode='lines',
        name='LSTM Forecast'
    ))

    fig.add_trace(go.Scatter(
        x=hybrid_forecast.index,
        y=hybrid_forecast,
        mode='lines',
        name='Hybrid Forecast',
        line=dict(width=4)
    ))

    st.plotly_chart(fig, use_container_width=True)

    # ----------- AI Recommendation ----------- #
    last_price = float(data['Close'].iloc[-1])
    future_price = float(hybrid_forecast.iloc[-1])


    if future_price > last_price:
        st.success("AI Recommendation: STRONG BUY 📈")
    elif future_price < last_price:
        st.error("AI Recommendation: SELL 📉")
    else:
        st.info("AI Recommendation: HOLD")

    st.write(f"Current Price: {round(last_price,2)}")
    st.write(f"Predicted Price (7 Days): {round(future_price,2)}")
