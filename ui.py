import os
import tempfile
import streamlit as st
from streamlit_chat import message
from app import get_ai_response
from search import web_search  

temp_dir = os.path.abspath("temp")
os.makedirs(temp_dir, exist_ok=True)
os.environ["TEMP"] = temp_dir
os.environ["TMP"] = temp_dir
tempfile.tempdir = temp_dir

pycache_dir = os.path.abspath("cache/pycache")
os.makedirs(pycache_dir, exist_ok=True)
os.environ["PYTHONPYCACHEPREFIX"] = pycache_dir

pip_cache = os.path.abspath("cache/pip")
os.makedirs(pip_cache, exist_ok=True)
os.environ["PIP_CACHE_DIR"] = pip_cache

st.set_page_config(page_title="My Chatbot", layout="wide")

if "history" not in st.session_state:
    st.session_state.history = []

st.title("💬 My Chatbot")

for idx, (u, b) in enumerate(st.session_state.history):
    message(u, is_user=True, key=f"user_{idx}")
    message(b, key=f"bot_{idx}")

prompt = st.chat_input("Type your message")

if prompt:
    st.session_state.history.append((prompt, "…"))
    idx = len(st.session_state.history) - 1
    message(prompt, is_user=True, key=f"user_{idx}")
    resp = get_ai_response(prompt)
    st.session_state.history[idx] = (prompt, resp)
    message(resp, key=f"bot_{idx}")






