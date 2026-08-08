import type { Candidate, ChatMessage, Competency, Curriculum, CurriculumDay, Feedback } from './types'

export const competencyForDay = (day: number): Competency => day <= 10 ? (day === 10 ? 'RAG' : 'Vector DBs') : day <= 15 ? 'Prompting' : day <= 22 ? 'Agentic AI' : day <= 24 ? 'MCP' : day <= 28 ? 'Deployment' : 'Production'

const questions: Record<Competency, string> = {
  RAG: 'Design the retrieval path for a healthcare assistant that must answer from both claims tables and policy documents. How would you route, rank, and ground the response?',
  'Vector DBs': 'Your semantic search is relevant but repeatedly misses exact policy identifiers. What index, retrieval, and evaluation changes would you investigate?',
  Prompting: 'A model must return a reliable, auditable action plan from retrieved context. How would you design its prompt and structured-output contract, and how would you test it?',
  'Agentic AI': 'You are building an agent that can choose between search, SQL, and a ticketing tool. How do you control its planning loop and recover from unreliable tool results?',
  MCP: 'How would you expose a sensitive internal tool through MCP while keeping permissions, input validation, and observability under control?',
  Deployment: 'Describe how you would take this application from local development to a resilient deployment. Include secrets, release safety, monitoring, and a failure scenario.',
  Production: 'A production AI feature has good offline quality but rising user complaints. What telemetry would you inspect, how would you isolate the issue, and what would you change first?',
}

export function selectInterviewDays(candidate: Candidate, curriculum: Curriculum) {
  const missions = new Map(candidate.missions.map((mission) => [mission.day, mission]))
  const candidates = curriculum.days.filter((day) => day.day >= 7).map((day) => ({ day, mission: missions.get(day.day), competency: competencyForDay(day.day) }))
  candidates.sort((a, b) => Number(Boolean(b.mission?.skipped || b.mission?.passed === false)) * 10 + (b.mission?.attempts ?? 0) - (Number(Boolean(a.mission?.skipped || a.mission?.passed === false)) * 10 + (a.mission?.attempts ?? 0)))
  const selected: CurriculumDay[] = []; const seen = new Set<Competency>()
  for (const item of candidates) if (!seen.has(item.competency) && selected.length < 4) { selected.push(item.day); seen.add(item.competency) }
  return selected
}

export function makeQuestion(days: CurriculumDay[], count: number, previous?: string): ChatMessage {
  const day = days[(count - 1) % days.length]; const competency = competencyForDay(day.day)
  const followUp = previous && count % 2 === 0 ? `You mentioned “${previous.split(/[,.]/)[0].slice(0, 82)}.” Let’s go one level deeper: what evidence would prove that decision is working in production, and what trade-off would you accept?` : questions[competency]
  return { role: 'interviewer', content: `Question ${count}. ${followUp}`, day, competency }
}

export function scoreAnswer(answer: string) {
  const signals = ['because', 'trade-off', 'metric', 'monitor', 'evaluate', 'fallback', 'latency', 'security', 'test', 'measure', 'failure', 'validation']
  return Math.max(1, Math.min(5, 1 + Math.floor(answer.trim().length / 100) + signals.filter((word) => answer.toLowerCase().includes(word)).length))
}

export function buildFeedback(history: ChatMessage[]): Feedback {
  const competencies: Feedback['competencies'] = { RAG: 0, 'Vector DBs': 0, Prompting: 0, 'Agentic AI': 0, MCP: 0, Deployment: 0, Production: 0 }
  const counts = { ...competencies }
  history.forEach((message, index) => { if (message.role === 'candidate') { const question = history.slice(0, index).reverse().find((item) => item.role === 'interviewer'); if (question?.competency) { competencies[question.competency] += message.score ?? 1; counts[question.competency] += 1 } } })
  const active = (Object.keys(counts) as Competency[]).filter((key) => counts[key]); active.forEach((key) => competencies[key] = Math.round(competencies[key] / counts[key] * 20))
  const overallScore = Math.round(active.reduce((sum, key) => sum + competencies[key], 0) / active.length)
  const order = [...active].sort((a, b) => competencies[b] - competencies[a])
  return { overallScore, recommendation: overallScore >= 85 ? 'Strong hire' : overallScore >= 70 ? 'Hire' : overallScore >= 50 ? 'Developing' : 'No hire', strengths: order.slice(0, 2).map((x) => `${x}: showed practical reasoning and clear trade-offs.`), gaps: order.slice(-2).reverse().map((x) => `${x}: add concrete metrics, failure modes, and validation steps.`), nextSteps: ['Build an evaluation set with known-good outcomes before changing prompts or retrieval.', 'Practice explaining one production failure end-to-end: detection, diagnosis, mitigation, prevention.', 'Write a short architecture decision record for a cohort project.'], competencies }
}
