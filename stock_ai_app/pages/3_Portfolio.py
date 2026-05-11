import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()
import streamlit as st
import yfinance as yf
import pandas as pd

# ---------------- AUTH CHECK ---------------- #
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.title("📊 My Portfolio")

# ---------------- SESSION STORAGE ---------------- #
if "portfolio" not in st.session_state:
    st.session_state.portfolio = []

# ---------------- ADD STOCK SECTION ---------------- #
st.subheader("➕ Add Stock to Portfolio")

col1, col2, col3 = st.columns(3)

with col1:
    ticker = st.text_input("Stock Ticker", "AAPL")

with col2:
    quantity = st.number_input("Quantity", min_value=1, value=1)

with col3:
    buy_price = st.number_input("Buy Price", min_value=0.0, value=100.0)

if st.button("Add Stock"):

    stock = yf.Ticker(ticker)
    current_price = stock.history(period="1d")["Close"].iloc[-1]

    st.session_state.portfolio.append({
        "Ticker": ticker.upper(),
        "Quantity": quantity,
        "Buy Price": buy_price,
        "Current Price": round(current_price, 2)
    })

    st.success(f"{ticker.upper()} added successfully!")

# ---------------- DISPLAY PORTFOLIO ---------------- #
st.subheader("📈 Portfolio Overview")

if st.session_state.portfolio:

    df = pd.DataFrame(st.session_state.portfolio)

    df["Investment"] = df["Quantity"] * df["Buy Price"]
    df["Current Value"] = df["Quantity"] * df["Current Price"]
    df["Profit / Loss"] = df["Current Value"] - df["Investment"]

    total_investment = df["Investment"].sum()
    total_value = df["Current Value"].sum()
    total_pl = df["Profit / Loss"].sum()

    # -------- TABLE -------- #
    st.dataframe(df, use_container_width=True)

    # -------- SUMMARY -------- #
    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Investment", f"${round(total_investment,2)}")
    col2.metric("📊 Current Value", f"${round(total_value,2)}")
    col3.metric(
        "📈 Total Profit/Loss",
        f"${round(total_pl,2)}",
        delta=round(total_pl,2)
    )

    # -------- PIE CHART -------- #
    st.subheader("📊 Portfolio Allocation")

    import plotly.express as px

    fig = px.pie(
        df,
        names="Ticker",
        values="Current Value",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    # -------- REMOVE STOCK -------- #
    st.subheader("❌ Remove Stock")

    remove_ticker = st.selectbox(
        "Select stock to remove",
        df["Ticker"].unique()
    )

    if st.button("Remove Stock"):
        st.session_state.portfolio = [
            stock for stock in st.session_state.portfolio
            if stock["Ticker"] != remove_ticker
        ]
        st.success(f"{remove_ticker} removed!")
        st.rerun()

else:
    st.info("No stocks added yet.")

 