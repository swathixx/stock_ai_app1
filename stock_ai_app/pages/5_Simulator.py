import streamlit as st
import yfinance as yf
import pandas as pd

# ===============================
# SIMPLE LOGIN CHECK (SAFE)
# ===============================
if "logged_in" in st.session_state:
    if not st.session_state.logged_in:
        st.warning("Please login first.")
        st.stop()

# ===============================
# PAGE TITLE
# ===============================
st.title("🎮 Trading Simulator")
st.write("Practice trading with virtual money.")

# ===============================
# INITIALIZE SESSION STATE
# ===============================
if "sim_balance" not in st.session_state:
    st.session_state.sim_balance = 10000.0

if "sim_portfolio" not in st.session_state:
    st.session_state.sim_portfolio = {}

if "sim_history" not in st.session_state:
    st.session_state.sim_history = []

# ===============================
# DISPLAY BALANCE
# ===============================
st.metric("💰 Virtual Balance", f"${round(st.session_state.sim_balance, 2)}")

st.markdown("---")

# ===============================
# TRADE SECTION
# ===============================
st.subheader("📈 Trade Stocks")

col1, col2, col3 = st.columns(3)

with col1:
    ticker = st.text_input("Stock Ticker", "AAPL")

with col2:
    quantity = st.number_input("Quantity", min_value=1, value=1)

with col3:
    action = st.selectbox("Action", ["Buy", "Sell"])

if st.button("Execute Trade"):

    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period="1d")

        if data.empty:
            st.error("Invalid ticker symbol!")
        else:
            current_price = float(data["Close"].iloc[-1])
            total_cost = current_price * quantity

            if action == "Buy":
                if total_cost <= st.session_state.sim_balance:
                    st.session_state.sim_balance -= total_cost
                    st.session_state.sim_portfolio[ticker.upper()] = \
                        st.session_state.sim_portfolio.get(ticker.upper(), 0) + quantity

                    st.session_state.sim_history.append(
                        f"Bought {quantity} {ticker.upper()} at ${round(current_price,2)}"
                    )
                    st.success("Stock Purchased Successfully!")
                else:
                    st.error("Not enough balance!")

            elif action == "Sell":
                if ticker.upper() in st.session_state.sim_portfolio and \
                   st.session_state.sim_portfolio[ticker.upper()] >= quantity:

                    st.session_state.sim_balance += total_cost
                    st.session_state.sim_portfolio[ticker.upper()] -= quantity

                    if st.session_state.sim_portfolio[ticker.upper()] == 0:
                        del st.session_state.sim_portfolio[ticker.upper()]

                    st.session_state.sim_history.append(
                        f"Sold {quantity} {ticker.upper()} at ${round(current_price,2)}"
                    )
                    st.success("Stock Sold Successfully!")
                else:
                    st.error("Not enough shares to sell!")

    except Exception as e:
        st.error(f"Error: {e}")

# ===============================
# CURRENT HOLDINGS
# ===============================
st.markdown("---")
st.subheader("📊 Current Holdings")

if st.session_state.sim_portfolio:

    portfolio_list = []

    for ticker, qty in st.session_state.sim_portfolio.items():
        stock = yf.Ticker(ticker)
        data = stock.history(period="1d")

        if not data.empty:
            current_price = float(data["Close"].iloc[-1])
            total_value = current_price * qty

            portfolio_list.append({
                "Ticker": ticker,
                "Quantity": qty,
                "Current Price": round(current_price, 2),
                "Total Value": round(total_value, 2)
            })

    if portfolio_list:
        df = pd.DataFrame(portfolio_list)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No valid holdings data.")

else:
    st.info("No holdings yet.")

# ===============================
# TRANSACTION HISTORY
# ===============================
st.markdown("---")
st.subheader("📝 Transaction History")

if st.session_state.sim_history:
    for record in reversed(st.session_state.sim_history):
        st.write(record)
else:
    st.write("No transactions yet.")

# ===============================
# RESET SIMULATOR
# ===============================
st.markdown("---")

if st.button("🔄 Reset Simulator"):
    st.session_state.sim_balance = 10000.0
    st.session_state.sim_portfolio = {}
    st.session_state.sim_history = []
    st.success("Simulator Reset Successfully!")
    st.rerun()
