"""
Panwar.ai - AI Chat Prototype
A fully functional ChatGPT-style prototype built with Streamlit.
No real AI API — responses are simulated with typing animation.
"""

import streamlit as st
import time
import random
import json
from datetime import datetime

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Panwar.ai",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────
FREE_MESSAGE_LIMIT = 10

SIMULATED_RESPONSES = [
    "This is a prototype version of Panwar.ai. Full AI responses will be available once API integration is complete.\n\n*(Simulated response for: \"{msg}\")*",
    "Great question! Panwar.ai is currently in prototype mode. Once the AI engine is connected, I'll be able to give you a detailed answer about \"{msg}\".\n\n— *Panwar.ai Prototype*",
    "Thanks for asking about \"{msg}\". Panwar.ai is being fine-tuned for launch. This placeholder confirms your message was received and the chat system is working perfectly.\n\n*[AI response will appear here after integration]*",
    "You asked: *\"{msg}\"*\n\nPanwar.ai is almost ready! The chat infrastructure is fully operational — we're just waiting on the AI backend. Stay tuned for the full experience.",
    "Prototype mode active ✦\n\nYour message — *\"{msg}\"* — has been received. The real Panwar.ai will provide intelligent, context-aware responses. For now, consider this a successful end-to-end test of the chat system!",
]

DEEP_THINK_RESPONSES = [
    "🧠 *Deep Thinking Mode engaged...*\n\nAnalyzing \"{msg}\" from multiple angles...\n\nThis is a prototype. Deep Thinking Mode will provide multi-step reasoning and chain-of-thought analysis once the AI engine is integrated.",
    "🧠 *Processing with extended reasoning...*\n\n**Step 1:** Parsing your query: \"{msg}\"\n**Step 2:** Cross-referencing knowledge base\n**Step 3:** Formulating response\n\n*[Full deep reasoning will be available post-launch]*",
]

# ─────────────────────────────────────────────
# CUSTOM CSS — Dark, premium, modern
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;1,9..40,300&family=DM+Mono:wght@400;500&display=swap');

/* ── Root Variables ── */
:root {
    --bg-base:        #0a0a0f;
    --bg-surface:     #111118;
    --bg-elevated:    #18181f;
    --bg-hover:       #1e1e28;
    --border:         #2a2a38;
    --border-subtle:  #1e1e2a;
    --accent:         #7c6aff;
    --accent-bright:  #9d8fff;
    --accent-glow:    rgba(124, 106, 255, 0.15);
    --accent-dim:     rgba(124, 106, 255, 0.08);
    --text-primary:   #f0f0f8;
    --text-secondary: #8888aa;
    --text-muted:     #55556a;
    --user-bubble:    #1a1a2e;
    --ai-bubble:      #111118;
    --success:        #22c55e;
    --warning:        #f59e0b;
    --danger:         #ef4444;
    --radius:         14px;
    --radius-sm:      8px;
    --radius-lg:      20px;
}

/* ── Global Reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
    background-color: var(--bg-base) !important;
    color: var(--text-primary) !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header, .stDeployButton { display: none !important; }
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}
section[data-testid="stSidebar"] > div:first-child {
    background: var(--bg-surface) !important;
    border-right: 1px solid var(--border-subtle) !important;
    padding: 0 !important;
}

/* ── Sidebar ── */
.sidebar-inner {
    display: flex;
    flex-direction: column;
    height: 100vh;
    padding: 20px 16px;
    gap: 6px;
}
.sidebar-logo {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 10px 20px;
    border-bottom: 1px solid var(--border-subtle);
    margin-bottom: 8px;
}
.logo-icon {
    width: 34px;
    height: 34px;
    background: linear-gradient(135deg, var(--accent), #b06aff);
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 17px;
    color: white;
    font-weight: 700;
    box-shadow: 0 0 20px var(--accent-glow);
}
.logo-text {
    font-size: 20px;
    font-weight: 600;
    letter-spacing: -0.5px;
    background: linear-gradient(135deg, #f0f0f8 30%, var(--accent-bright));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.logo-badge {
    font-size: 10px;
    font-weight: 500;
    color: var(--accent-bright);
    background: var(--accent-dim);
    border: 1px solid rgba(124,106,255,0.2);
    border-radius: 4px;
    padding: 1px 6px;
    letter-spacing: 0.5px;
    margin-left: auto;
}
.section-label {
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-muted);
    padding: 10px 10px 4px;
}
.history-item {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 9px 12px;
    border-radius: var(--radius-sm);
    cursor: pointer;
    font-size: 13px;
    color: var(--text-secondary);
    transition: all 0.15s ease;
    border: 1px solid transparent;
}
.history-item:hover {
    background: var(--bg-hover);
    color: var(--text-primary);
    border-color: var(--border-subtle);
}
.history-item.active {
    background: var(--accent-dim);
    color: var(--accent-bright);
    border-color: rgba(124,106,255,0.2);
}
.history-dot {
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: var(--text-muted);
    flex-shrink: 0;
}
.sidebar-footer {
    margin-top: auto;
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding-top: 12px;
    border-top: 1px solid var(--border-subtle);
}
.plan-card {
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 12px 14px;
}
.plan-card.pro {
    background: linear-gradient(135deg, rgba(124,106,255,0.12), rgba(176,106,255,0.08));
    border-color: rgba(124,106,255,0.3);
}
.plan-name {
    font-size: 12px;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.8px;
}
.plan-name span {
    color: var(--accent-bright);
}
.plan-limit {
    font-size: 11px;
    color: var(--text-muted);
    margin-top: 3px;
}
.user-card {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    border-radius: var(--radius-sm);
    background: var(--bg-elevated);
    border: 1px solid var(--border);
}
.user-avatar {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--accent), #b06aff);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 700;
    color: white;
    flex-shrink: 0;
}
.user-name { font-size: 13px; font-weight: 500; }
.user-email { font-size: 11px; color: var(--text-muted); }

/* ── Main Chat Area ── */
.main-layout {
    display: flex;
    flex-direction: column;
    height: 100vh;
    background: var(--bg-base);
}
.chat-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px 28px;
    border-bottom: 1px solid var(--border-subtle);
    background: rgba(10,10,15,0.8);
    backdrop-filter: blur(10px);
    position: sticky;
    top: 0;
    z-index: 10;
}
.chat-title {
    font-size: 15px;
    font-weight: 500;
    color: var(--text-secondary);
}
.chat-title span {
    color: var(--text-primary);
    font-weight: 600;
}
.think-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 11px;
    color: var(--accent-bright);
    background: var(--accent-dim);
    border: 1px solid rgba(124,106,255,0.25);
    border-radius: 20px;
    padding: 3px 10px;
}

/* ── Messages ── */
.messages-container {
    flex: 1;
    overflow-y: auto;
    padding: 28px max(28px, calc(50% - 380px));
    display: flex;
    flex-direction: column;
    gap: 20px;
}
.messages-container::-webkit-scrollbar { width: 4px; }
.messages-container::-webkit-scrollbar-track { background: transparent; }
.messages-container::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

.msg-row {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    animation: fadeSlideIn 0.25s ease forwards;
}
@keyframes fadeSlideIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
.msg-row.user { flex-direction: row-reverse; }
.msg-avatar {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
    font-weight: 700;
}
.msg-avatar.ai {
    background: linear-gradient(135deg, var(--accent), #b06aff);
    color: white;
    box-shadow: 0 0 14px var(--accent-glow);
}
.msg-avatar.user {
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    color: var(--text-secondary);
}
.msg-content { max-width: 80%; display: flex; flex-direction: column; gap: 4px; }
.msg-bubble {
    padding: 13px 17px;
    border-radius: var(--radius-lg);
    font-size: 14.5px;
    line-height: 1.65;
    white-space: pre-wrap;
    word-break: break-word;
}
.msg-bubble.ai {
    background: var(--ai-bubble);
    border: 1px solid var(--border-subtle);
    border-radius: 4px var(--radius-lg) var(--radius-lg) var(--radius-lg);
    color: var(--text-primary);
}
.msg-bubble.user {
    background: var(--user-bubble);
    border: 1px solid rgba(124,106,255,0.15);
    border-radius: var(--radius-lg) 4px var(--radius-lg) var(--radius-lg);
    color: var(--text-primary);
    text-align: right;
}
.msg-meta {
    font-size: 11px;
    color: var(--text-muted);
    padding: 0 4px;
}
.msg-row.user .msg-meta { text-align: right; }

/* ── Typing animation ── */
.typing-bubble {
    background: var(--ai-bubble);
    border: 1px solid var(--border-subtle);
    border-radius: 4px var(--radius-lg) var(--radius-lg) var(--radius-lg);
    padding: 15px 18px;
    display: inline-flex;
    gap: 5px;
    align-items: center;
}
.typing-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--accent);
    animation: typingPulse 1.2s infinite;
}
.typing-dot:nth-child(2) { animation-delay: 0.2s; }
.typing-dot:nth-child(3) { animation-delay: 0.4s; }
@keyframes typingPulse {
    0%, 80%, 100% { opacity: 0.3; transform: scale(0.8); }
    40%           { opacity: 1;   transform: scale(1.1); }
}

/* ── Empty state ── */
.empty-state {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 16px;
    text-align: center;
    padding: 40px;
}
.empty-logo {
    width: 64px; height: 64px;
    background: linear-gradient(135deg, var(--accent), #b06aff);
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    color: white;
    font-weight: 700;
    box-shadow: 0 0 40px var(--accent-glow);
    margin-bottom: 8px;
}
.empty-title {
    font-size: 26px;
    font-weight: 600;
    letter-spacing: -0.5px;
    background: linear-gradient(135deg, #f0f0f8 30%, var(--accent-bright));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.empty-subtitle {
    font-size: 15px;
    color: var(--text-secondary);
    max-width: 380px;
    line-height: 1.6;
}
.suggestion-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 12px;
    width: 100%;
    max-width: 500px;
}
.suggestion-chip {
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 11px 14px;
    font-size: 13px;
    color: var(--text-secondary);
    cursor: pointer;
    text-align: left;
    transition: all 0.15s;
}
.suggestion-chip:hover {
    border-color: var(--accent);
    color: var(--text-primary);
    background: var(--accent-dim);
}
.suggestion-chip .chip-icon { font-size: 16px; margin-bottom: 4px; display: block; }

/* ── Input area ── */
.input-area {
    padding: 16px max(28px, calc(50% - 380px)) 20px;
    border-top: 1px solid var(--border-subtle);
    background: rgba(10,10,15,0.8);
    backdrop-filter: blur(10px);
}
.input-row {
    display: flex;
    align-items: flex-end;
    gap: 10px;
    background: var(--bg-elevated);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 10px 14px;
    transition: border-color 0.2s;
}
.input-row:focus-within {
    border-color: var(--accent);
    box-shadow: 0 0 0 3px var(--accent-dim);
}
.input-hint {
    text-align: center;
    font-size: 11.5px;
    color: var(--text-muted);
    margin-top: 10px;
}

/* ── Progress bar ── */
.msg-progress-wrap {
    height: 3px;
    background: var(--border);
    border-radius: 10px;
    overflow: hidden;
    margin: 4px 0 8px;
}
.msg-progress-bar {
    height: 100%;
    background: linear-gradient(90deg, var(--accent), #b06aff);
    border-radius: 10px;
    transition: width 0.3s ease;
}

/* ── Warning banner ── */
.warning-banner {
    background: rgba(245,158,11,0.1);
    border: 1px solid rgba(245,158,11,0.3);
    border-radius: var(--radius-sm);
    padding: 10px 14px;
    font-size: 13px;
    color: #f59e0b;
    margin-bottom: 12px;
    text-align: center;
}

/* ── Streamlit widget overrides ── */
.stTextArea textarea {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: var(--text-primary) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14.5px !important;
    resize: none !important;
    padding: 0 !important;
    caret-color: var(--accent) !important;
}
.stTextArea textarea::placeholder { color: var(--text-muted) !important; }
.stTextArea > div { border: none !important; background: transparent !important; }
.stTextArea > div > div { border: none !important; background: transparent !important; padding: 0 !important; }

.stButton > button {
    background: var(--bg-elevated) !important;
    color: var(--text-secondary) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    padding: 8px 14px !important;
    transition: all 0.15s !important;
    white-space: nowrap !important;
}
.stButton > button:hover {
    background: var(--bg-hover) !important;
    color: var(--text-primary) !important;
    border-color: var(--accent) !important;
}

/* Primary send button */
div[data-testid="column"]:last-child .stButton > button {
    background: linear-gradient(135deg, var(--accent), #9d6aff) !important;
    color: white !important;
    border-color: transparent !important;
    box-shadow: 0 0 18px var(--accent-glow) !important;
}
div[data-testid="column"]:last-child .stButton > button:hover {
    background: linear-gradient(135deg, #8d7aff, #b07aff) !important;
    border-color: transparent !important;
}

.stToggle > label { color: var(--text-secondary) !important; font-size: 13px !important; }
.stToggle span[data-testid="stMarkdownContainer"] { color: var(--text-secondary) !important; }

/* ── Auth page ── */
.auth-wrapper {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--bg-base);
}
.auth-card {
    background: var(--bg-surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 40px;
    width: 100%;
    max-width: 400px;
    box-shadow: 0 0 60px rgba(124,106,255,0.06);
}
.stTextInput > div > div > input {
    background: var(--bg-elevated) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    padding: 10px 14px !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-dim) !important;
}
.stTextInput label { color: var(--text-secondary) !important; font-size: 13px !important; }

/* Radio tabs */
.stRadio > div { display: flex; gap: 8px; flex-direction: row !important; }
.stRadio > div > label {
    background: var(--bg-elevated) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    padding: 8px 20px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: var(--text-secondary) !important;
    cursor: pointer !important;
}
.stRadio > div > label[data-checked="true"] {
    background: var(--accent-dim) !important;
    border-color: var(--accent) !important;
    color: var(--accent-bright) !important;
}

div[data-testid="stForm"] .stButton > button {
    background: linear-gradient(135deg, var(--accent), #9d6aff) !important;
    color: white !important;
    border-color: transparent !important;
    width: 100% !important;
    padding: 12px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    margin-top: 6px !important;
}

/* Upgrade button */
.upgrade-btn > button {
    background: linear-gradient(135deg, var(--accent), #b06aff) !important;
    color: white !important;
    border-color: transparent !important;
    width: 100% !important;
    box-shadow: 0 0 20px var(--accent-glow) !important;
}

/* Scrollbar for sidebar */
section[data-testid="stSidebar"] ::-webkit-scrollbar { width: 3px; }
section[data-testid="stSidebar"] ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SESSION STATE INITIALISATION
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "logged_in": False,
        "username": "",
        "email": "",
        "plan": "free",                # "free" | "pro"
        "messages": [],               # list of {role, content, ts}
        "chat_history": [],           # list of past chat sessions
        "msg_count": 0,               # messages sent this session
        "deep_think": False,
        "is_typing": False,
        "auth_mode": "Login",
        "users_db": {},               # mock user store
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def get_initials(name: str) -> str:
    parts = name.strip().split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return name[:2].upper() if name else "U"

def fmt_time(ts: str) -> str:
    return ts  # already formatted on creation

def make_timestamp() -> str:
    now = datetime.now()
    return now.strftime("%I:%M %p")

def get_ai_response(user_msg: str) -> str:
    """Return a simulated AI response."""
    short = user_msg[:60] + ("..." if len(user_msg) > 60 else "")
    if st.session_state.deep_think:
        tmpl = random.choice(DEEP_THINK_RESPONSES)
    else:
        tmpl = random.choice(SIMULATED_RESPONSES)
    return tmpl.format(msg=short)

def can_send() -> bool:
    if st.session_state.plan == "pro":
        return True
    return st.session_state.msg_count < FREE_MESSAGE_LIMIT

def remaining_msgs() -> int:
    return max(0, FREE_MESSAGE_LIMIT - st.session_state.msg_count)

def new_chat():
    """Archive current chat and start fresh."""
    if st.session_state.messages:
        preview = st.session_state.messages[0]["content"][:40] + "..."
        ts = datetime.now().strftime("%b %d, %H:%M")
        st.session_state.chat_history.insert(0, {
            "preview": preview,
            "ts": ts,
            "messages": list(st.session_state.messages),
        })
    st.session_state.messages = []
    st.session_state.msg_count = 0

def download_chat() -> str:
    """Return chat as plain text for download."""
    lines = [f"Panwar.ai — Chat Export ({datetime.now().strftime('%Y-%m-%d %H:%M')})", "="*50]
    for m in st.session_state.messages:
        role = "You" if m["role"] == "user" else "Panwar.ai"
        lines.append(f"\n[{m['ts']}] {role}:\n{m['content']}")
    return "\n".join(lines)

def upgrade_to_pro():
    st.session_state.plan = "pro"

def logout():
    for key in ["logged_in", "username", "email", "messages", "chat_history",
                 "msg_count", "deep_think", "plan"]:
        if key in ["logged_in", "deep_think"]:
            st.session_state[key] = False
        elif key == "plan":
            st.session_state[key] = "free"
        elif key in ["messages", "chat_history"]:
            st.session_state[key] = []
        elif key in ["username", "email"]:
            st.session_state[key] = ""
        else:
            st.session_state[key] = 0

# ─────────────────────────────────────────────
# AUTH PAGE
# ─────────────────────────────────────────────
def render_auth():
    # Centering with columns
    col_l, col_c, col_r = st.columns([1, 1.4, 1])
    with col_c:
        st.markdown("""
        <div style="text-align:center; padding: 48px 0 32px;">
            <div style="width:60px;height:60px;background:linear-gradient(135deg,#7c6aff,#b06aff);
                        border-radius:16px;display:inline-flex;align-items:center;justify-content:center;
                        font-size:28px;font-weight:700;color:white;box-shadow:0 0 40px rgba(124,106,255,0.3);
                        margin-bottom:16px;">✦</div>
            <div style="font-size:28px;font-weight:700;letter-spacing:-0.5px;
                        background:linear-gradient(135deg,#f0f0f8 30%,#9d8fff);
                        -webkit-background-clip:text;-webkit-text-fill-color:transparent;">Panwar.ai</div>
            <div style="color:#8888aa;font-size:14px;margin-top:6px;">
                Your intelligent AI companion
            </div>
        </div>
        """, unsafe_allow_html=True)

        mode = st.radio("", ["Login", "Sign Up"], horizontal=True,
                        label_visibility="collapsed",
                        key="auth_radio")
        st.session_state.auth_mode = mode

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

        with st.form("auth_form", clear_on_submit=False):
            if mode == "Sign Up":
                name = st.text_input("Full Name", placeholder="Alex Panwar")
            email = st.text_input("Email", placeholder="you@example.com")
            password = st.text_input("Password", type="password", placeholder="••••••••")

            if mode == "Sign Up":
                confirm = st.text_input("Confirm Password", type="password", placeholder="••••••••")

            st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)
            submit = st.form_submit_button(
                "Create Account" if mode == "Sign Up" else "Sign In →",
                use_container_width=True
            )

            if submit:
                if mode == "Login":
                    db = st.session_state.users_db
                    if email in db and db[email]["password"] == password:
                        st.session_state.logged_in = True
                        st.session_state.username = db[email]["name"]
                        st.session_state.email = email
                        st.session_state.plan = db[email].get("plan", "free")
                        st.rerun()
                    elif email == "demo@panwar.ai" and password == "demo123":
                        # Demo account
                        st.session_state.logged_in = True
                        st.session_state.username = "Demo User"
                        st.session_state.email = email
                        st.rerun()
                    else:
                        st.error("Invalid credentials. Try demo@panwar.ai / demo123")

                else:  # Sign Up
                    if not name.strip():
                        st.error("Please enter your name.")
                    elif len(password) < 6:
                        st.error("Password must be at least 6 characters.")
                    elif password != confirm:
                        st.error("Passwords do not match.")
                    elif email in st.session_state.users_db:
                        st.error("Email already registered. Please log in.")
                    else:
                        st.session_state.users_db[email] = {
                            "name": name.strip(),
                            "password": password,
                            "plan": "free",
                        }
                        st.session_state.logged_in = True
                        st.session_state.username = name.strip()
                        st.session_state.email = email
                        st.success("Account created! Welcome to Panwar.ai ✦")
                        time.sleep(0.8)
                        st.rerun()

        st.markdown("""
        <div style="text-align:center; color:#55556a; font-size:12px; margin-top:16px;">
            Demo credentials: demo@panwar.ai / demo123
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        # Logo
        st.markdown(f"""
        <div class="sidebar-logo">
            <div class="logo-icon">✦</div>
            <div class="logo-text">Panwar.ai</div>
            <div class="logo-badge">{'PRO' if st.session_state.plan == 'pro' else 'BETA'}</div>
        </div>
        """, unsafe_allow_html=True)

        # New Chat
        if st.button("✦  New Chat", key="new_chat_btn", use_container_width=True):
            new_chat()
            st.rerun()

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        # Deep Think toggle
        deep = st.toggle("🧠 Deep Thinking Mode", value=st.session_state.deep_think, key="deep_toggle")
        st.session_state.deep_think = deep

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        # Chat History
        if st.session_state.chat_history:
            st.markdown('<div class="section-label">Recent Chats</div>', unsafe_allow_html=True)
            for i, chat in enumerate(st.session_state.chat_history[:8]):
                active = "active" if i == 0 else ""
                st.markdown(f"""
                <div class="history-item {active}">
                    <div class="history-dot"></div>
                    <div style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">
                        {chat['preview']}
                    </div>
                    <div style="font-size:10px;color:var(--text-muted);flex-shrink:0">{chat['ts']}</div>
                </div>
                """, unsafe_allow_html=True)

        # Spacer
        st.markdown("<div style='flex:1'></div>", unsafe_allow_html=True)

        # Download
        if st.session_state.messages:
            chat_txt = download_chat()
            st.download_button(
                "⬇  Export Chat",
                data=chat_txt,
                file_name=f"panwar_chat_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                mime="text/plain",
                use_container_width=True,
                key="dl_btn"
            )
            if st.button("🗑  Clear Chat", key="clear_btn", use_container_width=True):
                st.session_state.messages = []
                st.session_state.msg_count = 0
                st.rerun()

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

        # Plan card
        if st.session_state.plan == "free":
            used = st.session_state.msg_count
            pct = int((used / FREE_MESSAGE_LIMIT) * 100)
            st.markdown(f"""
            <div class="plan-card">
                <div class="plan-name">Free Plan</div>
                <div class="plan-limit">{used}/{FREE_MESSAGE_LIMIT} messages used</div>
                <div class="msg-progress-wrap" style="margin-top:8px">
                    <div class="msg-progress-bar" style="width:{pct}%"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
            st.markdown('<div class="upgrade-btn">', unsafe_allow_html=True)
            if st.button("⚡ Upgrade to Pro — Unlimited", key="upgrade_btn", use_container_width=True):
                upgrade_to_pro()
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="plan-card pro">
                <div class="plan-name">✦ <span>Pro Plan</span></div>
                <div class="plan-limit">Unlimited messages · Priority access</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        # User card + logout
        initials = get_initials(st.session_state.username)
        st.markdown(f"""
        <div class="user-card">
            <div class="user-avatar">{initials}</div>
            <div>
                <div class="user-name">{st.session_state.username}</div>
                <div class="user-email">{st.session_state.email}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
        if st.button("← Sign Out", key="logout_btn", use_container_width=True):
            logout()
            st.rerun()


# ─────────────────────────────────────────────
# CHAT UI
# ─────────────────────────────────────────────
def render_chat():
    msgs = st.session_state.messages
    is_pro = st.session_state.plan == "pro"

    # ── Header ──
    deep_label = '<span class="think-badge">🧠 Deep Think ON</span>' if st.session_state.deep_think else ""
    title = f"New Conversation" if not msgs else msgs[0]["content"][:36] + ("..." if len(msgs[0]["content"]) > 36 else "")
    st.markdown(f"""
    <div class="chat-header">
        <div class="chat-title"><span>{title}</span></div>
        <div style="display:flex;align-items:center;gap:12px">
            {deep_label}
            <div style="font-size:12px;color:var(--text-muted)">
                {'∞ messages' if is_pro else f'{remaining_msgs()} left'}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Messages area ──
    msg_container = st.container()
    with msg_container:
        if not msgs:
            # Empty state with suggestions
            initials = get_initials(st.session_state.username)
            st.markdown(f"""
            <div class="empty-state">
                <div class="empty-logo">✦</div>
                <div class="empty-title">Hello, {st.session_state.username.split()[0]}!</div>
                <div class="empty-subtitle">
                    Panwar.ai is ready. Ask me anything — I'm in prototype mode but
                    the full AI experience is coming soon.
                </div>
                <div class="suggestion-grid">
                    <div class="suggestion-chip">
                        <span class="chip-icon">🌍</span>
                        Explain climate change simply
                    </div>
                    <div class="suggestion-chip">
                        <span class="chip-icon">💡</span>
                        Give me a startup idea
                    </div>
                    <div class="suggestion-chip">
                        <span class="chip-icon">📝</span>
                        Write a professional email
                    </div>
                    <div class="suggestion-chip">
                        <span class="chip-icon">🧮</span>
                        Help me debug my code
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Render messages
            ai_init = "✦"
            user_init = get_initials(st.session_state.username)

            for m in msgs:
                if m["role"] == "user":
                    st.markdown(f"""
                    <div class="msg-row user">
                        <div class="msg-avatar user">{user_init}</div>
                        <div class="msg-content">
                            <div class="msg-bubble user">{m['content']}</div>
                            <div class="msg-meta">{m['ts']}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    content_html = m['content'].replace('\n', '<br>').replace('*', '')
                    st.markdown(f"""
                    <div class="msg-row ai">
                        <div class="msg-avatar ai">{ai_init}</div>
                        <div class="msg-content">
                            <div class="msg-bubble ai">{content_html}</div>
                            <div class="msg-meta">Panwar.ai · {m['ts']}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

    # ── Warning banner ──
    if not is_pro and remaining_msgs() <= 2 and remaining_msgs() > 0:
        st.markdown(f"""
        <div class="warning-banner">
            ⚠️ Only <strong>{remaining_msgs()} message{'s' if remaining_msgs()!=1 else ''}</strong> remaining on Free plan.
            Upgrade to Pro for unlimited access.
        </div>
        """, unsafe_allow_html=True)

    if not is_pro and not can_send():
        st.markdown("""
        <div class="warning-banner" style="background:rgba(239,68,68,0.1);border-color:rgba(239,68,68,0.3);color:#ef4444;">
            🚫 <strong>Message limit reached.</strong> Upgrade to Pro to continue chatting.
        </div>
        """, unsafe_allow_html=True)

    # ── Input area ──
    st.markdown('<div class="input-area">', unsafe_allow_html=True)

    col_input, col_send = st.columns([10, 1])
    with col_input:
        user_input = st.text_area(
            "",
            placeholder="Message Panwar.ai..." if can_send() else "Upgrade to Pro to send more messages",
            height=56,
            key="chat_input",
            label_visibility="collapsed",
            disabled=not can_send(),
        )
    with col_send:
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        send_clicked = st.button("↑", key="send_btn", disabled=not can_send())

    hint = "Press Send or Ctrl+Enter · Prototype mode · AI responses simulated"
    if st.session_state.deep_think:
        hint = "🧠 Deep Thinking Mode ON · Extended reasoning simulation"
    st.markdown(f'<div class="input-hint">{hint}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Handle send ──
    if send_clicked and user_input and user_input.strip():
        send_message(user_input.strip())


def send_message(text: str):
    """Add user message, simulate AI typing, then add AI response."""
    ts = make_timestamp()

    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": text,
        "ts": ts,
    })
    st.session_state.msg_count += 1

    # Show typing indicator then AI response
    with st.spinner(""):
        # Simulate thinking delay
        delay = random.uniform(1.2, 2.4)
        if st.session_state.deep_think:
            delay += random.uniform(1.0, 2.0)
        time.sleep(delay)

    # Generate and add AI response
    ai_text = get_ai_response(text)
    ai_ts = make_timestamp()
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_text,
        "ts": ai_ts,
    })

    st.rerun()


# ─────────────────────────────────────────────
# MAIN APP
# ─────────────────────────────────────────────
def main():
    if not st.session_state.logged_in:
        render_auth()
    else:
        render_sidebar()
        render_chat()


main()
