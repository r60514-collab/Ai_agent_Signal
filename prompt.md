1.generate me a prompt for the below problem statement for vibe coding


The Situation
The AI Cohort is a 31-day enterprise AI engineering program covering modern AI topics including:

Retrieval-Augmented Generation (RAG)
Vector Databases
Prompt Engineering
Agentic AI
Model Context Protocol (MCP)
AI Deployment
Production AI Systems
After 
completing the cohort, learners should be able to confidently explain 
the systems they built and the engineering decisions behind them.
However, preparing for technical interviews and effectively communicating this knowledge remains one of the biggest challenges.
Your task is to build an AI Interview Agent that conducts personalized technical interviews based on a candidate's learning journey throughout the cohort.
Your Challenge
Design and build an AI agent capable of conducting a realistic, multi-turn technical interview.
The interview should:

Assess the candidate's understanding of the concepts they have completed.
Adapt naturally throughout the conversation.
Ask intelligent follow-up questions.
Maintain context across the interview.
Provide actionable feedback at the end.
The overall experience should resemble a real technical interview rather than a scripted questionnaire.
What You're Given
Every team will receive the following resources:

1. Curriculum
A structured JSON containing the complete 31-day AI Cohort curriculum, including:

Modules
Daily topics
Learning objectives
Tools used throughout the program
2. Candidate Profiles
A collection of candidate profiles describing each participant's progress through the cohort, including:

Completed missions
Attempts
Skipped topics
Learning signals
3. Technical Specification
A separate document defining:

Required API contract
Submission requirements
Request/response formats
Minimum Requirements
Your solution must:

Conduct a conversational technical interview.
Ask a minimum of 8 questions covering at least 4 different curriculum days.
Generate follow-up questions based on previous responses.
Maintain conversation context throughout the interview.
Produce structured feedback at the end of the interview.
Expose the required HTTP endpoint defined in the Technical Specification.
You are free to choose any:

AI models
Frameworks
Agent orchestration strategy
Retrieval pipeline
System architecture
Out of Scope
The following are not required:

Voice interaction
User authentication
Persistent user accounts
Long-term conversation history
Mobile applications
Notes
All curriculum and candidate data provided for this challenge are synthetic and intended solely for the hackathon.
Teams may use any AI models, agent frameworks, vector databases, or supporting technologies.
Creativity in interview flow, reasoning, interaction design, and overall user experience is highly encouraged.
Attached Resources
Curriculum JSON
Candidate Profiles
Technical Specification





2.# Context & Goal
I am building an AI Technical Interview Agent for an enterprise AI engineering cohort hackathon. The goal is to build an interactive, multi-turn AI interviewer that evaluates candidates based on their cohort progress, adapts dynamically, asks follow-ups, and outputs structured feedback.

---

# Architecture & Requirements Summary

### Core Functionality
1. **Dynamic Candidate Context**: Ingest candidate profiles (`Completed missions`, `Attempts`, `Skipped topics`, `Learning signals`) and the curriculum JSON (`31-day AI Cohort curriculum`).
2. **Conversational Engine**:
   - Conduct a multi-turn, human-like technical interview (resembling a real senior AI engineering manager interview).
   - Minimum **8 questions** total, spanning at least **4 distinct curriculum days**.
   - Dynamically generate intelligent follow-ups based on the candidate's actual answers.
   - Maintain state/context across all conversational turns.
3. **Structured Evaluation & Feedback**:
   - Track key competencies (RAG, Vector DBs, Prompt Engineering, Agentic AI, MCP, Deployment, Production Systems).
   - Generate actionable, structured final feedback at the conclusion of the interview.
4. **API / Endpoint**:
   - Expose the required HTTP endpoint matching the provided `Technical Specification`.

### Tech Stack Rules
- **Backend Framework**: [Insert preferred: e.g., FastHTML / FastAPI / Next.js / Express]
- **AI / Agent Framework**: [Insert preferred: e.g., LangGraph / CrewAI / Vercel AI SDK / OpenAI Assistant API / LlamaIndex]
- **LLM**: [Insert preferred: e.g., Claude 3.5 Sonnet / GPT-4o]
- **Database / Memory**: In-memory session store (or Redis/Postgres if necessary, keep it lean). Voice, persistent user accounts, and auth are OUT of scope.

---

# Task Execution Plan for AI Assistant

Please execute this step-by-step:

### Step 1: Data Modeling & Schema Setup
- Create TypeScript types / Pydantic models for:
  - `Curriculum` (Modules, Daily topics, Learning objectives, Tools)
  - `CandidateProfile` (Completed missions, Attempts, Skipped topics, Learning signals)
  - `InterviewState` (Current turn count, covered topics/days count, chat history, topic scores)
  - `TechnicalSpec` HTTP Request/Response bodies as specified in the spec.

### Step 2: Agent Architecture & Prompt Engineering
- Set up an Agent State Machine (e.g., using LangGraph or a structured state handler):
  - **Initializer**: Ingests candidate profile + curriculum to select candidate-tailored curriculum days (min 4 days).
  - **Interviewer Node**: Generates realistic, non-scripted interview questions or follow-ups based on history.
  - **Evaluation Node**: Tracks coverage (ensuring $\ge 8$ questions across $\ge 4$ days) and candidate performance.
  - **Final Feedback Generator**: Compiles final JSON report detailing strengths, knowledge gaps, and actionable recommendations.

### Step 3: API Endpoint Implementation
- Create the primary HTTP route specified in the Technical Specification document.
- Ensure the API response contract strictly matches required request/response schemas.

### Step 4: Verification & Edge Cases
- Ensure skipped topics on candidate profiles are either probed gently or avoided per strategy.
- Validate that conversation state seamlessly maintains full context.

---

# How to Begin
Start by asking me to paste or provide the specific details from the attached resources (`Curriculum JSON`, `Candidate Profiles`, and `Technical Specification`). Once provided, outline the initial file tree and project setup before generating code.




3.generate me this project in react




4.while running the file the error occured fix it




