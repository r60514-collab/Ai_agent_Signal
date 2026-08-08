import sys
import time
import httpx

# ==========================================
# CONFIGURATION
# ==========================================
BASE_URL = "http://127.0.0.1:8000"  # FastAPI default address
CANDIDATE_ID = "1"                 # Must exist in your candidate_profiles.json

# Sample candidate responses designed to simulate realistic technical answers
SAMPLE_ANSWERS = [
    "In my RAG implementation, I used hybrid search combining dense vector embeddings with BM25 keyword search to ensure both semantic relevance and exact keyword matching.",
    "For chunking, I evaluated chunk sizes of 512 tokens with a 10% overlap. This kept full paragraphs intact while preserving boundary context for retrieval.",
    "I integrated Qdrant vector database using HNSW indexing for rapid cosine similarity lookups under high query volumes.",
    "When designing prompt templates, I enforced strict system roles, few-shot examples, and output formatting rules using XML tags to prevent hallucinations.",
    "For Agentic workflows, I implemented ReAct loops with structured tool routing so the model could evaluate intermediate results before proceeding to the next tool.",
    "I used Model Context Protocol (MCP) servers to expose external tools safely to the LLM agent via standardized JSON-RPC schemas.",
    "For deployment, I packaged the agent into a containerized FastAPI application with streaming responses over Server-Sent Events (SSE).",
    "To evaluate performance, I built an offline benchmark dataset and measured faithfulness, answer relevance, and context precision using Ragas framework."
]

def run_simulated_interview():
    client = httpx.Client(base_url=BASE_URL, timeout=60.0)

    print("=" * 70)
    print("      🚀 STARTING END-TO-END AUTOMATED INTERVIEW SIMULATOR       ")
    print("=" * 70)

    # --------------------------------------------------
    # STEP 1: START INTERVIEW SESSION
    # --------------------------------------------------
    print(f"\n[1/3] Initializing interview session for Candidate ID: '{CANDIDATE_ID}'...")
    try:
        start_payload = {"candidate_id": CANDIDATE_ID}
        res = client.post("/api/interview/start", json=start_payload)
        res.raise_for_status()
        start_data = res.json()
    except Exception as e:
        print(f"❌ Failed to connect to FastAPI server at {BASE_URL}.")
        print(f"   Make sure Uvicorn is running (`uvicorn backend.agent:app --reload`).")
        print(f"   Error details: {e}")
        sys.exit(1)

    session_id = start_data["session_id"]
    candidate_name = start_data.get("candidate_name", "Candidate")
    completed_days = start_data.get("completed_days_count", 0)
    current_q = start_data["first_question"]

    print(f"✅ Session Created successfully! (Session ID: {session_id})")
    print(f"   Candidate Name: {candidate_name}")
    print(f"   Completed Cohort Days: {completed_days}\n")

    # --------------------------------------------------
    # STEP 2: CONDUCT 8-TURN INTERVIEW LOOP
    # --------------------------------------------------
    print("=" * 70)
    print("                INTERVIEW CONVERSATION LOOP                   ")
    print("=" * 70)

    turn = 1
    is_complete = False
    final_feedback = None

    while not is_complete:
        print(f"\n🤖 [AI INTERVIEWER - Question {turn}]:")
        print(f"   \"{current_q}\"\n")

        # Pick simulated answer or fallback
        answer_text = (
            SAMPLE_ANSWERS[turn - 1]
            if turn <= len(SAMPLE_ANSWERS)
            else "I approached this by evaluating trade-offs, monitoring latency, and implementing robust error handling."
        )

        print(f"👤 [CANDIDATE ANSWER]:")
        print(f"   \"{answer_text}\"")

        # Submit answer to API
        answer_payload = {
            "session_id": session_id,
            "candidate_answer": answer_text
        }

        print("\n⏳ Submitting answer and awaiting AI response...")
        res = client.post("/api/interview/answer", json=answer_payload)
        res.raise_for_status()
        ans_data = res.json()

        is_complete = ans_data["is_interview_complete"]
        current_q = ans_data.get("next_question")
        final_feedback = ans_data.get("feedback")

        turn += 1
        time.sleep(1)  # Brief delay between turns

    # --------------------------------------------------
    # STEP 3: DISPLAY FINAL SCORECARD
    # --------------------------------------------------
    print("\n" + "═" * 70)
    print("                 🎉 INTERVIEW COMPLETED SUCCESSFULLY!             ")
    print("═" * 70)

    if final_feedback:
        print("\n📊 FINAL EVALUATION SCORECARD:")
        print(f"• Overall Score:          {final_feedback.get('overall_score', 'N/A')}")
        print(f"• Hiring Recommendation: {final_feedback.get('hiring_recommendation', 'N/A')}\n")

        print("🌟 Key Strengths:")
        for strength in final_feedback.get("key_strengths", []):
            print(f"  - {strength}")

        print("\n🎯 Areas for Improvement:")
        for gap in final_feedback.get("areas_for_improvement", []):
            print(f"  - {gap}")

        if "technical_summary" in final_feedback:
            print(f"\n📝 Technical Summary:\n  {final_feedback['technical_summary']}")
    else:
        print(ans_data)

    print("\n" + "═" * 70)

if __name__ == "__main__":
    run_simulated_interview()