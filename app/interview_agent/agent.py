from langchain_ollama import OllamaLLM
from app.interview_agent.prompts import SYSTEM_PROMPT, QUESTION_PROMPT
from app.interview_agent.memory import InterviewMemory
from app.rag.retriever import get_rag

# -----------------------------
# LLM Initialization
# -----------------------------
llm = OllamaLLM(
    model="mistral",
    temperature=0.7,
    num_ctx=2048,
    max_tokens=150
)

# 🔥 Proper warm-up (realistic workload)
llm.invoke(
    "You are an interviewer. Ask one short technical interview question about Python."
)

# -----------------------------
# Interview Agent
# -----------------------------
class InterviewAgent:
    def __init__(self, role, skills, difficulty):
        self.role = role
        self.skills = skills
        self.difficulty = difficulty
        self.memory = InterviewMemory()
        self.current_skill = 0
        self.questions_per_skill = 2
        self.skill_question_count = 0


        # Singleton RAG (loaded once)
        self.rag = get_rag()

    def next_question(self):
        if self.current_skill >= len(self.skills):
            return "✅ Thank you! The interview is complete. Our team will review your responses."
        skill = self.skills[self.current_skill]

        rag_context = self.rag.get_context(
            query=f"{skill} interview",
            k=1
        )

        prompt = f"""
{SYSTEM_PROMPT}

Job Context:
{rag_context}

{QUESTION_PROMPT.format(
    role=self.role,
    skill=skill,
    difficulty=self.difficulty
)}
"""

        question = llm.invoke(prompt)
        self.memory.add("AI", question)
        return question

    def receive_answer(self, answer):
        self.memory.add("Candidate", answer)
        self.skill_question_count += 1

        if self.skill_question_count >= self.questions_per_skill:
            self.skill_question_count = 0
            self.current_skill += 1

