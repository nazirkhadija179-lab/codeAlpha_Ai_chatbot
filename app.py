import streamlit as st
from responses import responses

# ===================================
# PAGE CONFIG
# ===================================

st.set_page_config(
    page_title="Basic Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ===================================
# TITLE
# ===================================

st.title("🤖 Basic Chatbot")

st.write(
    "CodeAlpha Python Internship Project"
)

# ===================================
# SESSION STATE
# ===================================

if "chat" not in st.session_state:

    st.session_state.chat = []

# ===================================
# FUNCTION
# ===================================

def chatbot_reply(user_message):

    message = user_message.lower().strip()

    if message in responses:

        return responses[message]

    else:

        return (
            "❓ Sorry! I don't understand."
        )

# ===================================
# DISPLAY CHAT
# ===================================

for sender, message in st.session_state.chat:

    if sender == "User":

        st.chat_message("user").write(message)

    else:

        st.chat_message("assistant").write(message)

# ===================================
# INPUT
# ===================================

user_input = st.chat_input(
    "Type your message..."
)

if user_input:

    st.session_state.chat.append(
        ("User", user_input)
    )

    reply = chatbot_reply(user_input)

    st.session_state.chat.append(
        ("Bot", reply)
    )

    st.rerun()

# ===================================
# CLEAR CHAT
# ===================================

st.sidebar.title("Menu")

if st.sidebar.button("🗑️ Clear Chat"):

    st.session_state.chat = []

    st.rerun()
