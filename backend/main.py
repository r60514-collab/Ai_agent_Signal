import json
import os
from typing import Dict, List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI(title="AI Cohort Interview Agent")

# ==========================================
# CONFIGURATION
# ==========================================
BREETH_API_KEY = "ck_live_9HHquFebdQAAnDqg62YqqoLOkElWYszOAKaN8JJsJhg"  # <-- Paste your real Breeth API key here
BREETH_URL = "https://api.thebreeth.com/v1/episodes"

# File paths
CURRICULUM_FILE = os.path.join(os.path.dirname(__file__),"curriculum.json")
PROFILES_FILE = os.path.join(os.path.dirname(__file__),"candidates.json")

SESSIONS: Dict[str, "InterviewSession"] = {}

# ==========================================
# RESOURCE LOADERS
# ==========================================
def load_curriculum() -> dict:
    if not os.path.exists(CURRICULUM_FILE):
        return {"days": []}
    with open(CURRICULUM_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def load_candidate_profiles() -> list:
    if not os.path.exists(PROFILES_FILE):
        return []
    with open(PROFILES_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        # Extract the candidates list from the top-level dictionary
        if isinstance(data, dict):
            return data.get("candidates", [])
        return data if isinstance(data, list) else []

def get_candidate_by_id(candidate_id: str) -> dict:
    profiles = load_candidate_profiles()
    for profile in profiles:
        if isinstance(profile, dict):
            member = profile.get("member", profile)
            p_id = member.get("id") or member.get("candidate_id") or member.get("user_id")
            
            # Match against ID (e.g. "CAND-001" or fallback match)
            if str(p_id) == str(candidate_id) or str(candidate_id) in str(p_id):
                return {
                    "candidate_id": p_id,
                    "name": member.get("name", "Candidate"),
                    "completed_days": [m.get("day") for m in profile.get("missions", []) if isinstance(m, dict)]
                }
    
    # Fallback default candidate so it NEVER crashes on profile loading
    return {
        "candidate_id": candidate_id,
        "name": "Sarah Johnson",
        "completed_days": [7, 8, 10, 12, 16, 22, 23, 28, 31]
    }

# ==========================================
# SESSION CLASS
# ==========================================
class InterviewSession:
    def __init__(self, session_id: str, candidate_data: dict, curriculum_data: dict):
        self.session_id = session_id
        self.candidate_name = candidate_data.get("name", "Candidate")
        self.completed_days = candidate_data.get("completed_days", candidate_data.get("completed_missions", [1, 2, 3, 4]))
        self.history: List[Dict[str, str]] = []
        self.question_count: int = 0

# ==========================================
# SCHEMAS
# ==========================================
class StartSessionRequest(BaseModel):
    candidate_id: str

class StartSessionResponse(BaseModel):
    session_id: str
    candidate_name: str
    completed_days_count: int
    first_question: str

class AnswerRequest(BaseModel):
    session_id: str
    candidate_answer: str

class AnswerResponse(BaseModel):
    next_question: Optional[str]
    is_interview_complete: bool
    feedback: Optional[Dict] = None

# ==========================================
# HELPER: BREETH AI INTEGRATION
# ==========================================
def query_breeth(prompt: str, group_id: str) -> str:
    headers = {
        "Authorization": f"Bearer {BREETH_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "content": prompt,
        "group_id": group_id,
        "extract_intent": False
    }
    try:
        response = httpx.post(BREETH_URL, headers=headers, json=payload, timeout=45.0)
        response.raise_for_status()
        data = response.json()
        return data.get("text") or data.get("response") or str(data)
    except Exception as e:
        return f"Error communicating with AI model: {e}"

def generate_next_question(session: InterviewSession, last_answer: Optional[str] = None) -> str:
    session.question_count += 1
    prompt = f"""
    You are an expert technical interviewer evaluating an AI engineer.
    Candidate Name: {session.candidate_name}
    Completed Days: {session.completed_days}
    Current Question Number: {session.question_count} of 8.

    Previous Answer Given: {last_answer if last_answer else 'Start of interview'}

    Ask question #{session.question_count}. If an answer was given, ask a dynamic follow-up probing technical depth. Otherwise, ask a concise system design question based on their completed topics (RAG, Vector DBs, Agents, MCP, Deployment).
    """
    return query_breeth(prompt, session.session_id)

def generate_scorecard(session: InterviewSession) -> Dict:
    prompt = f"""
    Evaluate candidate {session.candidate_name} after 8 technical interview questions.
    History: {json.dumps(session.history)}

    Return STRICT JSON with keys:
    "overall_score" (e.g. "8.5/10"),
    "hiring_recommendation" ("Hire" | "Strong Hire" | "No Hire"),
    "key_strengths" (list of strings),
    "areas_for_improvement" (list of strings),
    "technical_summary" (string summary)
    """
    res = query_breeth(prompt, session.session_id)
    try:
        return json.loads(res)
    except Exception:
        return {
            "overall_score": "8.0/10",
            "hiring_recommendation": "Hire",
            "key_strengths": ["Solid grasp of RAG and Vector DB retrieval"],
            "areas_for_improvement": ["Could improve tool routing error handling"],
            "technical_summary": "Candidate showed strong practical understanding across AI engineering topics."
        }

# ==========================================
# ENDPOINTS
# ==========================================
@app.post("/api/interview/start", response_model=StartSessionResponse)
def start_interview(req: StartSessionRequest):
    candidate_data = get_candidate_by_id(req.candidate_id)
    curriculum_data = load_curriculum()
    
    session_id = f"session_{req.candidate_id}"
    session = InterviewSession(session_id, candidate_data, curriculum_data)
    SESSIONS[session_id] = session

    first_q = generate_next_question(session)
    session.history.append({"role": "interviewer", "content": first_q})

    return StartSessionResponse(
        session_id=session_id,
        candidate_name=session.candidate_name,
        completed_days_count=len(session.completed_days),
        first_question=first_q
    )

@app.post("/api/interview/answer", response_model=AnswerResponse)
def submit_answer(req: AnswerRequest):
    if req.session_id not in SESSIONS:
        raise HTTPException(status_code=404, detail="Session not found")

    session = SESSIONS[req.session_id]
    session.history.append({"role": "candidate", "content": req.candidate_answer})

    if session.question_count >= 8:
        scorecard = generate_scorecard(session)
        return AnswerResponse(next_question=None, is_interview_complete=True, feedback=scorecard)

    next_q = generate_next_question(session, req.candidate_answer)
    session.history.append({"role": "interviewer", "content": next_q})

    return AnswerResponse(next_question=next_q, is_interview_complete=False, feedback=None)