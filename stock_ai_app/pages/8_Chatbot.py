import streamlit as st

st.title("🤖 Investor Support Assistant")

# Chat history
if "inv_chat" not in st.session_state:
    st.session_state.inv_chat = []

# Knowledge base
knowledge = {

"risk":
"Stock market has risk due to volatility. Use diversification and stop loss.",

"diversify":
"Diversification reduces risk by spreading investment.",

"loss":
"Loss happens due to market conditions, company performance, or global events.",

"buy":
"Buy decision should consider AI prediction, fundamentals, and trend.",

"sell":
"Sell when risk increases or target profit achieved.",

"arima":
"ARIMA predicts future based on past statistical patterns.",

"lstm":
"LSTM learns complex deep learning patterns in stock data.",

"hybrid":
"Hybrid model combines ARIMA and LSTM for higher accuracy.",

"safe":
"No investment is 100% safe. Risk management is important."

}

# Show chat
for chat in st.session_state.inv_chat:
    with st.chat_message(chat["role"]):
        st.write(chat["msg"])

# Input
user = st.chat_input("Ask your investment doubt...")

if user:

    st.session_state.inv_chat.append({"role":"user","msg":user})

    with st.chat_message("user"):
        st.write(user)

    reply = "I will help you with investment guidance."

    for key in knowledge:
        if key in user.lower():
            reply = knowledge[key]
            break

    with st.chat_message("assistant"):
        st.write(reply)

    st.session_state.inv_chat.append({"role":"assistant","msg":reply})