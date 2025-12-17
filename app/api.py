from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from app.interview_agent.agent import InterviewAgent
from app.evaluation.scorer import score_response
from app.evaluation.bias_checker import detect_bias

app = FastAPI(title="AI Voice Interviewer")

# ------------------------
# Pydantic Models
# ------------------------

class StartRequest(BaseModel):
    role: str
    skills: List[str]
    difficulty: str

class StartResponse(BaseModel):
    question: str

class AnswerRequest(BaseModel):
    answer: str

class AnswerResponse(BaseModel):
    next_question: str
    score: float
    bias_flags: List[str]

# ------------------------
# Global Interview Agent
# ------------------------

agent: InterviewAgent | None = None

# ------------------------
# Routes
# ------------------------

@app.get("/")
def root():
    return {"status": "AI Voice Interviewer API is running"}

@app.post("/start", response_model=StartResponse)
def start_interview(req: StartRequest):
    global agent
    agent = InterviewAgent(
        role=req.role,
        skills=req.skills,
        difficulty=req.difficulty
    )

    question = agent.next_question()
    return {"question": question}

@app.post("/answer", response_model=AnswerResponse)
def submit_answer(req: AnswerRequest):
    global agent
    if agent is None:
        return {"next_question": "", "score": 0.0, "bias_flags": ["interview_not_started"]}

    agent.receive_answer(req.answer)

    score = score_response(req.answer)
    bias = detect_bias(req.answer)
    next_question = agent.next_question()

    return {
        "next_question": next_question,
        "score": score,
        "bias_flags": bias
    }
