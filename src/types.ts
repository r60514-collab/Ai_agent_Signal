export type Mission = { day: number; title: string; passed?: boolean; skipped?: boolean; attempts?: number }
export type Candidate = { member: { id: string; name: string; jobRole: string; yearsExperience: number; education: string; status: string }; missions: Mission[]; signals: { commitDays: number; missionsCompleted: number; missionsFirstTry: number } }
export type CurriculumDay = { day: number; title: string; type: string; tools: string[]; objectives: string[] }
export type Curriculum = { cohort: string; modules: { n: number; title: string; days: number[] }[]; days: CurriculumDay[] }
export type Competency = 'RAG' | 'Vector DBs' | 'Prompting' | 'Agentic AI' | 'MCP' | 'Deployment' | 'Production'
export type ChatMessage = { role: 'interviewer' | 'candidate'; content: string; day?: CurriculumDay; competency?: Competency; score?: number }
export type Feedback = { overallScore: number; recommendation: 'Strong hire' | 'Hire' | 'Developing' | 'No hire'; strengths: string[]; gaps: string[]; nextSteps: string[]; competencies: Record<Competency, number> }
