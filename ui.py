import streamlit as st
from app import ask_bot

st.set_page_config(
    page_title="EduCoach – Coaching Assistant",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0f0f13;
    min-height: 100vh;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 0 !important;
    max-width: 780px !important;
    margin: 0 auto;
}

/* ── Hero Header ── */
.hero {
    background: linear-gradient(160deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    border-bottom: 1px solid rgba(255,255,255,0.07);
    padding: 2.5rem 2.5rem 2rem;
    position: relative;
    overflow: hidden;
}

.hero::before {
    content: '';
    position: absolute;
    width: 320px;
    height: 320px;
    background: radial-gradient(circle, rgba(99,102,241,0.15) 0%, transparent 70%);
    top: -80px;
    right: -60px;
    border-radius: 50%;
    pointer-events: none;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(99,102,241,0.15);
    border: 1px solid rgba(99,102,241,0.35);
    border-radius: 100px;
    padding: 4px 14px;
    font-size: 11.5px;
    font-weight: 500;
    color: #a5b4fc;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 1rem;
}

.hero-badge .dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #818cf8;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}

.hero-title {
    font-family: 'DM Serif Display', Georgia, serif;
    font-size: 2.6rem;
    font-weight: 400;
    color: #f1f5f9;
    line-height: 1.15;
    margin: 0 0 0.6rem;
    letter-spacing: -0.01em;
}

.hero-title em {
    color: #818cf8;
    font-style: italic;
}

.hero-subtitle {
    font-size: 15px;
    color: #94a3b8;
    font-weight: 300;
    margin: 0;
    line-height: 1.6;
}

/* ── Quick Topics ── */
.topics-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 1.4rem;
}

.topic-chip {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 100px;
    padding: 6px 14px;
    font-size: 12.5px;
    color: #cbd5e1;
    cursor: pointer;
    transition: all 0.2s ease;
    white-space: nowrap;
}

.topic-chip:hover {
    background: rgba(99,102,241,0.18);
    border-color: rgba(99,102,241,0.45);
    color: #a5b4fc;
}

/* ── Chat Container ── */
.chat-area {
    padding: 1.5rem 2rem;
    min-height: 420px;
    display: flex;
    flex-direction: column;
    gap: 1.2rem;
}

/* ── Messages ── */
.msg-row {
    display: flex;
    gap: 12px;
    align-items: flex-start;
}

.msg-row.user { flex-direction: row-reverse; }

.avatar {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    flex-shrink: 0;
    font-weight: 600;
}

.avatar.bot {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: #fff;
}

.avatar.user {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    color: #e2e8f0;
    font-size: 12px;
}

.bubble {
    max-width: 75%;
    padding: 0.75rem 1.1rem;
    border-radius: 16px;
    font-size: 14.5px;
    line-height: 1.65;
}

.bubble.bot {
    background: #1e1e2e;
    border: 1px solid rgba(255,255,255,0.07);
    color: #e2e8f0;
    border-top-left-radius: 4px;
}

.bubble.user {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    color: #fff;
    border-top-right-radius: 4px;
}

/* ── Empty State ── */
.empty-state {
    text-align: center;
    padding: 3rem 2rem;
    color: #475569;
}

.empty-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    opacity: 0.5;
}

.empty-state p {
    font-size: 15px;
    margin: 0;
    color: #64748b;
}

/* ── Thinking Indicator ── */
.thinking {
    display: flex;
    align-items: center;
    gap: 5px;
    padding: 0.65rem 1rem;
    background: #1e1e2e;
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    border-top-left-radius: 4px;
    width: fit-content;
}

.thinking span {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #6366f1;
    animation: bounce 1.2s infinite ease-in-out;
}
.thinking span:nth-child(2) { animation-delay: 0.2s; }
.thinking span:nth-child(3) { animation-delay: 0.4s; }

@keyframes bounce {
    0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
    40% { transform: scale(1); opacity: 1; }
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: rgba(255,255,255,0.05);
    margin: 0 2rem;
}

/* ── Input Bar ── */
.input-bar {
    background: #1a1a2e;
    border-top: 1px solid rgba(255,255,255,0.07);
    padding: 1.2rem 2rem 1.5rem;
}

.input-label {
    font-size: 11px;
    font-weight: 500;
    color: #475569;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

/* Override Streamlit's chat input */
.stChatInputContainer {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    padding: 4px 8px !important;
    transition: border-color 0.2s !important;
}

.stChatInputContainer:focus-within {
    border-color: rgba(99,102,241,0.5) !important;
    background: rgba(99,102,241,0.05) !important;
}

.stChatInputContainer textarea {
    color: #e2e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14.5px !important;
    background: transparent !important;
}

.stChatInputContainer textarea::placeholder {
    color: #475569 !important;
}

.stChatInputContainer button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    border-radius: 8px !important;
    border: none !important;
}

/* ── Streamlit chat messages override ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    padding: 0 !important;
}

/* ── Stats Bar ── */
.stats-bar {
    display: flex;
    gap: 2rem;
    padding: 1rem 2.5rem;
    border-top: 1px solid rgba(255,255,255,0.05);
    background: rgba(0,0,0,0.2);
}

.stat-item { text-align: center; }

.stat-value {
    font-size: 17px;
    font-weight: 600;
    color: #818cf8;
}

.stat-label {
    font-size: 11px;
    color: #475569;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

</style>
""", unsafe_allow_html=True)


# ── Hero Section ──
st.markdown("""
<div class="hero">
    <div class="hero-badge">
        <span class="dot"></span>
        AI Coaching Assistant
    </div>
    <h1 class="hero-title">Your personal<br><em>learning guide</em></h1>
    <p class="hero-subtitle">Ask about courses, fees, schedules, demos, and more.<br>Get instant, accurate answers tailored to your goals.</p>
    <div class="topics-row">
        <span class="topic-chip">📚 Course Catalog</span>
        <span class="topic-chip">💰 Fees & Pricing</span>
        <span class="topic-chip">🎯 Demo Sessions</span>
        <span class="topic-chip">📅 Schedules</span>
        <span class="topic-chip">🏆 Certifications</span>
        <span class="topic-chip">👥 Batch Info</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Chat History State ──
if "messages" not in st.session_state:
    st.session_state.messages = []


# ── Chat Area ──
chat_container = st.container()

with chat_container:
    if not st.session_state.messages:
        st.markdown("""
        <div class="chat-area">
            <div class="empty-state">
                <div class="empty-icon">💬</div>
                <p>No messages yet. Ask me anything about our coaching programs!</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="chat-area">', unsafe_allow_html=True)
        for msg in st.session_state.messages:
            role = msg["role"]
            content = msg["content"]
            if role == "user":
                st.markdown(f"""
                <div class="msg-row user">
                    <div class="avatar user">You</div>
                    <div class="bubble user">{content}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="msg-row bot">
                    <div class="avatar bot">🎓</div>
                    <div class="bubble bot">{content}</div>
                </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


# ── Stats Bar ──
msg_count = len(st.session_state.messages)
q_count = sum(1 for m in st.session_state.messages if m["role"] == "user")
st.markdown(f"""
<div class="stats-bar">
    <div class="stat-item">
        <div class="stat-value">{q_count}</div>
        <div class="stat-label">Questions Asked</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">{msg_count}</div>
        <div class="stat-label">Total Messages</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">24/7</div>
        <div class="stat-label">Available</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── Input ──
st.markdown('<div class="input-bar"><div class="input-label">Your Question</div>', unsafe_allow_html=True)

user_input = st.chat_input("e.g. What are the fees for the Data Science course?")

st.markdown('</div>', unsafe_allow_html=True)

# ── Handle Input ──
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.spinner(""):
        response = ask_bot(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()