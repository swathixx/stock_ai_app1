import streamlit as st

st.set_page_config(
    page_title="IntelliTrade AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION ---------------- #
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# ---------------- CUSTOM CSS ---------------- #
def load_css():
    st.markdown("""
    <style>
    .main-title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #00F5A0;
    }
    .sub-title {
        text-align: center;
        font-size: 18px;
        color: gray;
    }
    .login-box {
        padding: 40px;
        border-radius: 20px;
        background-color: #1e293b;
        box-shadow: 0px 0px 30px rgba(0,255,150,0.2);
    }
    </style>
    """, unsafe_allow_html=True)


# ---------------- LOGIN PAGE ---------------- #
def login():
    load_css()

    st.markdown("<div class='main-title'>IntelliTrade AI</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Hybrid ARIMA + LSTM Stock Prediction</div>", unsafe_allow_html=True)
    st.markdown("<br><br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        st.markdown("<div class='login-box'>", unsafe_allow_html=True)

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):
            if username == "admin" and password == "1234":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid Credentials")

        st.markdown("</div>", unsafe_allow_html=True)


# ---------------- MAIN FLOW ---------------- #
if not st.session_state.logged_in:
    login()
else:
    st.sidebar.title("📊 IntelliTrade AI")
    st.sidebar.success("Online")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("Welcome to IntelliTrade AI")
    st.write("Use the sidebar to navigate between modules.")
