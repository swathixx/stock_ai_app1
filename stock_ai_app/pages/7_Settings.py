import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()
import streamlit as st

# ===============================
# LOGIN CHECK (SAFE)
# ===============================
if "logged_in" in st.session_state:
    if not st.session_state.logged_in:
        st.warning("Please login first.")
        st.stop()

st.title("⚙️ Settings")

st.write("Manage application preferences and reset data.")

st.markdown("---")

# ===============================
# THEME SECTION
# ===============================
st.subheader("🎨 Theme Settings")

if "theme" not in st.session_state:
    st.session_state.theme = "Light"

theme_choice = st.selectbox(
    "Choose Theme",
    ["Light", "Dark"],
    index=0 if st.session_state.theme == "Light" else 1
)

st.session_state.theme = theme_choice

if theme_choice == "Dark":
    st.info("Dark theme enabled (Use Streamlit dark mode in settings).")
else:
    st.info("Light theme enabled.")

st.markdown("---")

# ===============================
# SIMULATOR SETTINGS
# ===============================
st.subheader("🎮 Simulator Settings")

if "sim_balance" not in st.session_state:
    st.session_state.sim_balance = 10000.0

new_balance = st.number_input(
    "Set Starting Balance",
    min_value=1000.0,
    value=float(st.session_state.sim_balance),
    step=1000.0
)

if st.button("Update Balance"):
    st.session_state.sim_balance = new_balance
    st.success(f"Simulator balance updated to ${new_balance}")

st.markdown("---")

# ===============================
# DATA RESET SECTION
# ===============================
st.subheader("🗑️ Reset Data")

col1, col2 = st.columns(2)

with col1:
    if st.button("Clear Portfolio"):
        st.session_state.portfolio = []
        st.success("Portfolio cleared!")

with col2:
    if st.button("Clear Simulator"):
        st.session_state.sim_balance = 10000.0
        st.session_state.sim_portfolio = {}
        st.session_state.sim_history = []
        st.success("Simulator reset!")

st.markdown("---")

# ===============================
# APP INFO
# ===============================
st.subheader("ℹ️ About This App")

st.markdown("""
This is an AI-powered stock analysis and trading simulation platform.

Features:
- 📈 Hybrid Stock Prediction (ARIMA + LSTM)
- 📊 Portfolio Management
- 🎮 Trading Simulator
- 📚 Learning Hub
- 📄 PDF Report Generation

Developed using:
- Python
- Streamlit
- TensorFlow
- yFinance
- Plotly
""")
