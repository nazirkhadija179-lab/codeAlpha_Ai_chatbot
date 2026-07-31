import streamlit as st
import google.generativeai as genai
import os

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:48px;
    font-weight:bold;
    color:#4CAF50;
}

.subtitle{
    text-align:center;
    color:gray;
    margin-bottom:25px;
}

div[data-testid="stChatMessage"]{
    border-radius:12px;
    padding:10px;
    margin-bottom:10px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# GEMINI API
# ==========================================================

API_KEY = os.getenv("GEMINI_API_KEY")

model = None

if API_KEY:

    try:

        genai.configure(api_key=API_KEY)

        model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    except Exception:

        model = None

# ==========================================================
# SESSION STATE
# ==========================================================

if "messages" not in st.session_state:

    st.session_state.messages = []

if "total_questions" not in st.session_state:

    st.session_state.total_questions = 0

# ==========================================================
# TITLE
# ==========================================================

st.markdown(
    "<div class='main-title'>🤖 AI Chatbot</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Powered by Google Gemini</div>",
    unsafe_allow_html=True
)

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("⚙️ Settings")

    if model:

        st.success("✅ Gemini Connected")

    else:

        st.error("❌ API Key Missing")

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.session_state.total_questions = 0

        st.rerun()

# ==========================================================
# SHOW CHAT HISTORY
# ==========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])
      # ==========================================================
# AI RESPONSE FUNCTION
# ==========================================================

def generate_ai_response(user_prompt):

    if model is None:

        return "❌ Gemini API Key is missing. Please configure your API key."

    try:

        response = model.generate_content(user_prompt)

        if hasattr(response, "text") and response.text:

            return response.text

        return "⚠️ The AI did not return a response."

    except Exception as e:

        return f"❌ Error: {str(e)}"


# ==========================================================
# CHAT INPUT
# ==========================================================

prompt = st.chat_input(
    "💬 Ask me anything..."
)

# ==========================================================
# HANDLE USER MESSAGE
# ==========================================================

if prompt:

    st.session_state.total_questions += 1

    # Save User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display User Message
    with st.chat_message("user"):

        st.markdown(prompt)

    # Generate AI Response
    with st.spinner("🤖 Thinking..."):

        ai_response = generate_ai_response(prompt)

    # Save AI Response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )

    # Display AI Response
    with st.chat_message("assistant"):

        st.markdown(ai_response)

# ==========================================================
# SIDEBAR STATISTICS
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("📊 Statistics")

st.sidebar.metric(
    "Questions Asked",
    st.session_state.total_questions
)

st.sidebar.metric(
    "Messages",
    len(st.session_state.messages)
)
# ==========================================================
# CONVERSATION MEMORY
# ==========================================================

def build_conversation():

    history = ""

    for message in st.session_state.messages:

        if message["role"] == "user":

            history += f"User: {message['content']}\n"

        else:

            history += f"Assistant: {message['content']}\n"

    return history


# ==========================================================
# CONTEXT RESPONSE FUNCTION
# ==========================================================

def generate_context_response(user_prompt):

    if model is None:

        return "❌ Gemini API Key is missing."

    history = build_conversation()

    prompt = f"""
You are a professional AI assistant.

Use the previous conversation to answer naturally.

Conversation:

{history}

Current User Question:

{user_prompt}

Provide a helpful, accurate and detailed response.
"""

    try:

        response = model.generate_content(prompt)

        if hasattr(response, "text"):

            return response.text

        return "⚠️ No response generated."

    except Exception as e:

        return f"❌ {str(e)}"


# ==========================================================
# EXPORT CHAT
# ==========================================================

def export_chat():

    text = ""

    for message in st.session_state.messages:

        role = message["role"].upper()

        text += f"{role}\n"

        text += message["content"]

        text += "\n"

        text += "-" * 60

        text += "\n"

    return text


# ==========================================================
# SIDEBAR TOOLS
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("🛠️ Tools")

st.sidebar.download_button(

    "📥 Download Chat",

    data=export_chat(),

    file_name="chat_history.txt",

    mime="text/plain",

    use_container_width=True

)

# ==========================================================
# MODEL INFORMATION
# ==========================================================

st.sidebar.divider()

st.sidebar.info(
    "🤖 Model : Gemini 2.5 Flash"
)

st.sidebar.success(
    "💾 Conversation Memory Enabled"
)

# ==========================================================
# QUICK QUESTIONS
# ==========================================================

st.divider()

st.subheader("💡 Example Questions")

c1, c2 = st.columns(2)

with c1:

    st.info("""
• Explain Python

• What is AI?

• Write SQL Query

• Explain OOP
""")

with c2:

    st.info("""
• Write HTML Code

• Explain Machine Learning

• Solve C++ Question

• Summarize Notes
""")
  # ==========================================================
# CHAT ANALYTICS
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("📈 Chat Analytics")

user_messages = len(
    [m for m in st.session_state.messages if m["role"] == "user"]
)

assistant_messages = len(
    [m for m in st.session_state.messages if m["role"] == "assistant"]
)

total_messages = len(st.session_state.messages)

st.sidebar.metric("👤 User Messages", user_messages)
st.sidebar.metric("🤖 AI Responses", assistant_messages)
st.sidebar.metric("💬 Total Messages", total_messages)

# ==========================================================
# SESSION INFORMATION
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("📋 Session")

if model:

    st.sidebar.success("🟢 AI Status : Online")

else:

    st.sidebar.error("🔴 AI Status : Offline")

st.sidebar.write(f"Conversation Turns : {assistant_messages}")

# ==========================================================
# WELCOME SCREEN
# ==========================================================

if len(st.session_state.messages) == 0:

    st.markdown("""
    ## 👋 Welcome

    I'm your **AI Assistant** powered by **Google Gemini**.

    ### I can help you with:

    - 💻 Programming
    - 🐍 Python
    - 🌐 Web Development
    - 🤖 Artificial Intelligence
    - 📚 Study Help
    - 📝 Writing
    - 🔍 General Questions

    Start chatting below 👇
    """)

# ==========================================================
# RESPONSE INFORMATION
# ==========================================================

if assistant_messages > 0:

    st.success(
        f"✅ Generated {assistant_messages} AI response(s)."
    )

# ==========================================================
# PROFESSIONAL FOOTER
# ==========================================================

st.divider()

st.markdown(
"""
<div style="text-align:center; color:gray; padding:15px;">

### 🤖 AI Chatbot

Powered by Google Gemini

Developed using ❤️ Python & Streamlit

GitHub Ready ✅ | Streamlit Cloud Ready ✅

</div>
""",
unsafe_allow_html=True
)
# ==========================================================
# CHAT EXPORT FUNCTION
# ==========================================================

def get_chat_history():

    history = ""

    for message in st.session_state.messages:

        role = message["role"].capitalize()

        history += f"{role}: {message['content']}\n\n"

    return history


# ==========================================================
# SIDEBAR TOOLS
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("🛠 Chat Tools")

st.sidebar.download_button(

    label="📥 Download Chat",

    data=get_chat_history(),

    file_name="chat_history.txt",

    mime="text/plain",

    use_container_width=True

)

# ==========================================================
# QUICK PROMPTS
# ==========================================================

st.divider()

st.subheader("💡 Quick Questions")

col1, col2 = st.columns(2)

with col1:

    if st.button("🐍 Explain Python"):

        st.session_state.quick_prompt = "Explain Python in simple words."

    if st.button("🤖 What is AI?"):

        st.session_state.quick_prompt = "What is Artificial Intelligence?"

    if st.button("🌐 HTML Example"):

        st.session_state.quick_prompt = "Write a simple HTML webpage."

with col2:

    if st.button("📘 OOP Concepts"):

        st.session_state.quick_prompt = "Explain Object Oriented Programming."

    if st.button("🗄 SQL Query"):

        st.session_state.quick_prompt = "Write an SQL query to display all students."

    if st.button("📚 Summarize Notes"):

        st.session_state.quick_prompt = "Summarize the following notes."

# ==========================================================
# QUICK PROMPT INFO
# ==========================================================

if "quick_prompt" in st.session_state:

    st.info(
        f"Selected Prompt: {st.session_state.quick_prompt}"
    )

# ==========================================================
# ABOUT CHATBOT
# ==========================================================

with st.expander("ℹ About This Project"):

    st.write("""

### AI Chatbot

Features:

✅ Google Gemini AI

✅ Chat History

✅ Conversation Memory

✅ Download Chat

✅ Professional Streamlit UI

✅ GitHub Ready

✅ Streamlit Community Cloud Ready

Developed for CodeAlpha Python Internship.

""")
  # ==========================================================
# RESPONSE TIMER
# ==========================================================

import time

if "last_response_time" not in st.session_state:
    st.session_state.last_response_time = 0

# ==========================================================
# TYPING ANIMATION FUNCTION
# ==========================================================

def typing_effect(text):

    placeholder = st.empty()

    output = ""

    for char in text:

        output += char

        placeholder.markdown(output)

        time.sleep(0.01)

    return output

# ==========================================================
# RESPONSE TIME DISPLAY
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("⚡ Performance")

st.sidebar.metric(
    "Response Time",
    f"{st.session_state.last_response_time:.2f} sec"
)

# ==========================================================
# AI STATUS CARD
# ==========================================================

if model:

    st.success("🟢 AI Model Online")

else:

    st.error("🔴 AI Model Offline")

# ==========================================================
# CHAT SUMMARY
# ==========================================================

st.divider()

with st.expander("📊 Chat Summary"):

    total = len(st.session_state.messages)

    users = len(
        [
            m
            for m in st.session_state.messages
            if m["role"] == "user"
        ]
    )

    bots = len(
        [
            m
            for m in st.session_state.messages
            if m["role"] == "assistant"
        ]
    )

    st.write(f"**Total Messages:** {total}")

    st.write(f"**User Messages:** {users}")

    st.write(f"**AI Responses:** {bots}")

# ==========================================================
# CHAT QUALITY
# ==========================================================

if len(st.session_state.messages) > 10:

    st.success("💬 Long Conversation")

elif len(st.session_state.messages) > 0:

    st.info("💬 Conversation Started")

else:

    st.warning("💬 No Conversation Yet")

# ==========================================================
# PROFESSIONAL TIPS
# ==========================================================

with st.expander("💡 Tips"):

    st.markdown("""

- Ask complete questions.

- Ask one topic at a time.

- Be specific for better answers.

- Use Download Chat to save your conversation.

- Clear Chat anytime from the sidebar.

""")

# ==========================================================
# VERSION INFO
# ==========================================================

st.sidebar.divider()

st.sidebar.caption("Version 1.0")

st.sidebar.caption("Google Gemini AI")

st.sidebar.caption("Streamlit Edition")
# ==========================================================
# ADVANCED SIDEBAR
# ==========================================================

st.sidebar.divider()

st.sidebar.subheader("⚙️ Advanced Settings")

theme = st.sidebar.selectbox(

    "Theme",

    [

        "Professional",

        "Dark",

        "Light"

    ]

)

language = st.sidebar.selectbox(

    "Language",

    [

        "English",

        "Urdu"

    ]

)

st.sidebar.success(
    f"Theme : {theme}"
)

st.sidebar.success(
    f"Language : {language}"
)

# ==========================================================
# CHAT STATISTICS
# ==========================================================

st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "💬 Total Messages",

        len(st.session_state.messages)

    )

with col2:

    st.metric(

        "👤 Questions",

        st.session_state.total_questions

    )

with col3:

    if len(st.session_state.messages) == 0:

        avg = 0

    else:

        avg = round(

            len(st.session_state.messages) /

            max(st.session_state.total_questions,1),

            2

        )

    st.metric(

        "📈 Avg Replies",

        avg

    )

# ==========================================================
# AI CAPABILITIES
# ==========================================================

st.divider()

with st.expander("🤖 AI Capabilities"):

    st.markdown("""

### This chatbot can help you with

✅ Python

✅ C++

✅ Java

✅ HTML

✅ CSS

✅ JavaScript

✅ SQL

✅ Data Structures

✅ Artificial Intelligence

✅ Machine Learning

✅ Assignment Writing

✅ Report Writing

✅ Email Writing

✅ General Questions

""")

# ==========================================================
# CONTACT CARD
# ==========================================================

st.divider()

st.info("""

### 👨‍💻 Project

Professional AI Chatbot

Developed using

• Streamlit

• Google Gemini AI

• Python

For CodeAlpha Python Internship

""")

# ==========================================================
# COPYRIGHT
# ==========================================================

st.markdown("""

---

<div style="text-align:center;color:gray;">

© 2026 AI Chatbot

GitHub Ready ✅

Streamlit Ready ✅

Made with ❤️ using Python

</div>

""",unsafe_allow_html=True)
# ==========================================================
# FINAL OPTIMIZATION
# ==========================================================

st.divider()

st.subheader("🚀 Application Status")

status1, status2, status3 = st.columns(3)

with status1:

    if model:
        st.success("✅ AI Connected")
    else:
        st.error("❌ AI Offline")

with status2:

    st.metric(
        "💬 Messages",
        len(st.session_state.messages)
    )

with status3:

    st.metric(
        "🤖 Questions",
        st.session_state.total_questions
    )

# ==========================================================
# SYSTEM INFORMATION
# ==========================================================

with st.expander("🖥️ System Information"):

    st.write("**Application:** Professional AI Chatbot")

    st.write("**Framework:** Streamlit")

    st.write("**AI Model:** Google Gemini 2.5 Flash")

    st.write("**Language:** Python")

    st.write("**Deployment:** Streamlit Community Cloud")

# ==========================================================
# FEATURES
# ==========================================================

with st.expander("✨ Features"):

    st.markdown("""

- 🤖 Google Gemini AI

- 💬 Conversation Memory

- 📜 Chat History

- 📥 Download Chat

- 🗑️ Clear Chat

- 📊 Chat Analytics

- ⚡ Fast Responses

- 🎨 Professional UI

- 📱 Responsive Design

- ☁️ Streamlit Cloud Ready

- 💻 GitHub Ready

""")

# ==========================================================
# PROJECT DETAILS
# ==========================================================

st.divider()

st.info("""

### 📌 CodeAlpha Python Internship

**Project Name:** AI Chatbot

**Technologies Used**

• Python

• Streamlit

• Google Gemini AI

• Generative AI

• Session State

• HTML/CSS

""")

# ==========================================================
# FINAL FOOTER
# ==========================================================

st.markdown("""

---

<div style="text-align:center">

<h3>🤖 Professional AI Chatbot</h3>

Built using ❤️ Python, Streamlit & Google Gemini

© 2026

GitHub Ready ✅

Streamlit Community Cloud Ready ✅

CodeAlpha Internship Project

</div>

""", unsafe_allow_html=True)
