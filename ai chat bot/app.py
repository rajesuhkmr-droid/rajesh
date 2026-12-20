"""
My AI Chatbot - built with Streamlit + Claude API
Run with:  streamlit run app.py
"""

import os

import anthropic
import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")
st.title("🤖 My AI Chatbot")
st.caption("Built by Rajesh | Python + Streamlit + Claude API")

# ---------- 2. Sidebar (settings) ----------
with st.sidebar:
    st.header("⚙️ Settings")

    # API key: first try environment variable, else ask in the sidebar
    # Order: Streamlit secrets (deployed app) -> environment variable -> sidebar box
    default_key = ""
    try:
        default_key = st.secrets["ANTHROPIC_API_KEY"]
    except Exception:
        default_key = os.environ.get("ANTHROPIC_API_KEY", "")

    if default_key:
        api_key = default_key
        st.success("API key loaded securely ✅")
    else:
        api_key = st.text_input("Anthropic API Key", type="password")

    model = st.selectbox(
        "Model",
        ["claude-sonnet-4-5", "claude-haiku-4-5"],
        help="Sonnet = smart. Haiku = faster & cheaper.",
    )

    language = st.selectbox(
        "Reply language",
        ["Tanglish", "English", "Tamil"],
    )

    system_prompt = (
        "You are a friendly and helpful AI assistant. "
        f"Reply in {language}. Keep answers clear and simple."
    )

    if st.button("🗑️ Clear chat"):
        st.session_state.messages = []
        st.rerun()

# ---------- 3. Chat history (memory) ----------
# st.session_state keeps data alive between reruns of the script
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show all old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- 4. Handle new user message ----------
user_input = st.chat_input("Type your message here...")

if user_input:
    if not api_key:
        st.warning("Sidebar la API key kudu machan 🔑")
        st.stop()

    # Save + show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call Claude and stream the reply
    client = anthropic.Anthropic(api_key=api_key)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_reply = ""
        try:
            with client.messages.stream(
                model=model,
                max_tokens=1024,
                system=system_prompt,
                messages=st.session_state.messages,
            ) as stream:
                for text in stream.text_stream:
                    full_reply += text
                    placeholder.markdown(full_reply + "▌")
            placeholder.markdown(full_reply)
        except anthropic.AuthenticationError:
            full_reply = "❌ API key thappu. Check pannu."
            placeholder.error(full_reply)
        except Exception as e:
            full_reply = f"❌ Error: {e}"
            placeholder.error(full_reply)

    # Save assistant reply
    st.session_state.messages.append({"role": "assistant", "content": full_reply})
