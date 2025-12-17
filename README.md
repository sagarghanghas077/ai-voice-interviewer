# 🎤 AI Voice Interviewer (Local‑First Hiring System)

A **privacy‑first, local AI interviewer** that conducts job‑aware interviews, speaks questions aloud, maintains conversational context, and automatically generates **PDF interview debrief reports**.

This project mirrors the core capabilities of modern AI hiring platforms (like JayT / JobTwine) while intentionally running **fully offline** using local inference.

---

## ✨ Key Features

* 🧠 **Local LLM Interviewer**
  Uses Ollama + open‑source LLMs (Mistral/Llama) for interview question generation.

* 📄 **RAG‑Powered, Job‑Aware Questions**
  Questions are grounded in the job description using Retrieval‑Augmented Generation (FAISS + embeddings).

* 💬 **Stateful Interview Flow**
  Maintains conversation history and progresses skill‑by‑skill like a real interview.

* 🔊 **AI Voice Interviewer (TTS)**
  Questions are spoken aloud using local text‑to‑speech (pyttsx3) with a user‑controlled toggle.

* 📝 **Text‑Based Candidate Responses**
  Stable, distraction‑free input for clear technical answers.

* 📄 **Auto‑Generated PDF Debrief Reports**
  One‑click downloadable PDF summarizing the full interview conversation.

* 🔒 **Privacy‑First, Offline Design**
  No cloud APIs, no data leaves the machine.

---

## 🏗️ Architecture Overview

```
┌───────────────┐        HTTP        ┌────────────────┐
│  Streamlit UI │ ───────────────▶ │  FastAPI API   │
│               │                  │                │
│ • Chat UI     │                  │ • Interview    │
│ • TTS Toggle  │                  │   Agent        │
│ • PDF Export  │                  │ • RAG Logic    │
└───────▲───────┘                  └───────▲────────┘
        │                                   │
        │ Local TTS                         │ Local LLM
        │ (pyttsx3)                         │ (Ollama)
        │                                   │
        └────────────── Local Machine ──────┘
```

---

## 📁 Project Structure

```
.
├── app/
│   ├── api.py                  # FastAPI endpoints
│   ├── interview_agent/
│   │   ├── agent.py             # Interview logic
│   │   ├── prompts.py           # System & question prompts
│   │   └── memory.py            # Conversation memory
│   ├── rag/
│   │   └── retriever.py         # FAISS‑based RAG retriever
│   ├── voice/
│   │   └── tts.py               # Local text‑to‑speech
│   └── reports/
│       └── pdf_report.py        # PDF debrief generator
│
├── data/
│   └── job_descriptions/
│       └── data_scientist.txt   # Job context for RAG
│
├── streamlit_app.py             # Frontend UI
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run Locally

### 1️⃣ Prerequisites

* Python 3.9+
* Ollama installed and running

```bash
ollama pull mistral
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Start Backend (FastAPI)

```bash
uvicorn app.api:app --reload
```

---

### 4️⃣ Start Frontend (Streamlit)

```bash
streamlit run streamlit_app.py
```

Open: `http://localhost:8501`

---

## 📄 PDF Auto‑Debrief Reports

After answering a few questions, click **“Generate PDF Report”** to download a structured interview summary containing:

* Role & skills
* Timestamp
* All interviewer questions
* All candidate responses

This mirrors real hiring debriefs used by recruiters.

---

## 🔊 AI Voice Interviewer

* Uses **local TTS (pyttsx3)**
* Runs asynchronously (non‑blocking)
* Can be toggled ON/OFF from the sidebar

Designed to simulate a realistic interview experience without cloud dependencies.

---

## 🔐 Why This Project Is Local‑Only

This system is intentionally designed as a **local‑first AI application**:

* Heavy LLM inference (Ollama)
* OS‑level text‑to‑speech
* Privacy‑sensitive interview data

Deploying such workloads on free cloud platforms is impractical and misleading. The architecture is **cloud‑ready in principle**, but local execution best reflects real‑world constraints.

---

## 🧠 Key Engineering Highlights

* Retrieval‑Augmented Generation (RAG)
* Stateful conversational agent
* Async TTS integration
* Modular, extensible architecture
* Production‑style error handling
* Clear separation of UI, API, and AI logic

---

## 📌 Use Cases

* AI hiring platform prototypes
* Interview simulation tools
* Internal recruitment automation demos
* Privacy‑first AI research projects

---

## 📜 License

MIT License

---

## 🙌 Author

Built as a **portfolio‑grade AI systems project** demonstrating real‑world generative AI engineering.
