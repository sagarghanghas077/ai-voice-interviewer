import streamlit as st
import requests
import tempfile
from app.voice.tts import speak
from app.reports.pdf_report import generate_interview_report

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Voice Interviewer",
    page_icon="🎤",
    layout="wide"
)

st.title("🎤 AI Interviewer (JayT-style)")
st.caption("AI-powered interview simulation using RAG and local LLMs")

# -----------------------------
# Sidebar Configuration
# -----------------------------
st.sidebar.header("Interview Setup")

role = st.sidebar.text_input("Role", "Data Scientist")

skills = st.sidebar.multiselect(
    "Skills",
    [
        "Python", "Machine Learning", "SQL", "Statistics",
        "Deep Learning", "NLP", "TensorFlow", "PyTorch"
    ],
    default=["Python", "Machine Learning", "SQL"]
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"],
    index=1
)

enable_voice = st.sidebar.checkbox(
    "🔊 AI Voice",
    value=True,
    help="AI will speak questions aloud"
)

start_btn = st.sidebar.button("🚀 Start Interview")

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

# -----------------------------
# Start Interview
# -----------------------------
if start_btn:
    with st.spinner("AI Interviewer is preparing your first question..."):
        res = requests.post(
            f"{API_URL}/start",
            json={
                "role": role,
                "skills": skills,
                "difficulty": difficulty
            },
            timeout=300
        )

    if res.status_code != 200 or not res.text.strip():
        st.error("Backend did not return a valid response yet.")
        st.stop()

    question = res.json().get("question", "No question received.")

    st.session_state.messages = [
        {"role": "ai", "content": question}
    ]
    st.session_state.interview_started = True

    # store metadata for PDF
    st.session_state.role = role
    st.session_state.skills = skills

    # 🔊 Speak first question
    if enable_voice:
        speak(question)

# -----------------------------
# Chat UI
# -----------------------------
st.markdown("### 🗣️ Interview Conversation")

for msg in st.session_state.messages:
    with st.chat_message("assistant" if msg["role"] == "ai" else "user"):
        st.markdown(msg["content"])

# -----------------------------
# Text Answer Input
# -----------------------------
if st.session_state.interview_started:

    st.markdown("---")
    st.subheader("🧑‍💻 Your Answer")

    user_input = st.text_area(
        "Type your response",
        height=140,
        placeholder="Explain your approach, assumptions, and decisions clearly..."
    )

    submit = st.button("📨 Submit Answer")

    if submit and user_input.strip():
        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        with st.spinner("Analyzing answer and preparing next question..."):
            res = requests.post(
                f"{API_URL}/answer",
                json={"answer": user_input},
                timeout=300
            )

        if res.status_code != 200 or not res.text.strip():
            st.error("Backend error while generating next question.")
            st.stop()

        next_q = res.json().get("next_question", "")

        st.session_state.messages.append(
            {"role": "ai", "content": next_q}
        )

        # 🔊 Speak next question
        if enable_voice:
            speak(next_q)

        st.rerun()

# -----------------------------
# PDF Auto-Debrief Report
# -----------------------------
if st.session_state.interview_started and len(st.session_state.messages) >= 2:
    st.markdown("---")
    st.subheader("📄 Interview Debrief Report")

    st.write(
        "Download a complete interview summary including questions and answers."
    )

    if st.button("⬇️ Generate PDF Report"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            pdf_path = tmp.name

        generate_interview_report(
            file_path=pdf_path,
            role=st.session_state.role,
            skills=st.session_state.skills,
            messages=st.session_state.messages
        )

        with open(pdf_path, "rb") as f:
            st.download_button(
                label="📥 Download Interview Report",
                data=f,
                file_name="AI_Interview_Debrief_Report.pdf",
                mime="application/pdf"
            )
