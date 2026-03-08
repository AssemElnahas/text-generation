import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI Chat", layout="centered")

# ------------------ CSS STYLE ------------------ #

st.markdown("""
<style>

.stApp {
background: linear-gradient(135deg,#1f2a44,#0f172a);
}

.chat-window{
background: rgba(255,255,255,0.08);
backdrop-filter: blur(25px);
border-radius: 25px;
padding: 30px;
width: 700px;
margin:auto;
box-shadow: 0px 15px 40px rgba(0,0,0,0.5);
}

.title{
color:white;
font-size:28px;
font-weight:600;
margin-bottom:20px;
}

.user-bubble{
background:#f4c6a5;
padding:12px 18px;
border-radius:15px;
margin:10px 0;
max-width:70%;
}

.ai-bubble{
background:#c6f1eb;
padding:12px 18px;
border-radius:15px;
margin:10px 0;
max-width:70%;
}

input{
border-radius:20px !important;
}
.text_input{
    color: #fff;
}
.stButton button{
background: linear-gradient(135deg,#34d399,#10b981);
border:none;
color:white;
padding:10px 25px;
border-radius:20px;
font-weight:600;
}

.stButton button:hover{
background: linear-gradient(135deg,#10b981,#059669);
}

</style>
""", unsafe_allow_html=True)

# ------------------ WINDOW ------------------ #

st.markdown('<div class="chat-window">', unsafe_allow_html=True)

st.markdown('<div class="title">🤖 AI Assistant</div>', unsafe_allow_html=True)

# ------------------ API KEY ------------------ #

api_key = st.text_input("Enter API Key", type="password")

# ------------------ CHAT MEMORY ------------------ #

if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ DISPLAY CHAT ------------------ #

for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.markdown(
            f'<div class="user-bubble">{msg["content"]}</div>',
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f'<div class="ai-bubble">{msg["content"]}</div>',
            unsafe_allow_html=True
        )

# ------------------ INPUT ------------------ #

prompt = st.text_input("Type a message...")

# ------------------ SEND BUTTON ------------------ #

if st.button("Send"):

    if not api_key:
        st.warning("Please enter your API key")
        st.stop()

    if prompt:

        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=api_key
        )

        try:

            response = client.chat.completions.create(
                model="moonshotai/Kimi-K2.5:novita",
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ]
            )

            ai_reply = response.choices[0].message.content

        except Exception as e:
            ai_reply = f"Error: {str(e)}"

        st.session_state.messages.append(
            {"role": "assistant", "content": ai_reply}
        )

        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)