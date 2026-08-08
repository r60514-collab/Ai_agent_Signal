import { useMemo, useState } from 'react'
import curriculumData from '../curriculum.json'
import candidateData from '../candidates.json'
import { buildFeedback, competencyForDay, makeQuestion, scoreAnswer, selectInterviewDays } from './interviewEngine'
import type { Candidate, ChatMessage, Curriculum } from './types'

const curriculum = curriculumData as Curriculum
const candidates = (candidateData as { candidates: Candidate[] }).candidates

export default function App() {
  const [candidateId, setCandidateId] = useState(candidates[0].member.id)
  const [history, setHistory] = useState<ChatMessage[]>([])
  const [draft, setDraft] = useState('')
  const [started, setStarted] = useState(false)
  const candidate = candidates.find((item) => item.member.id === candidateId) ?? candidates[0]
  const days = useMemo(() => selectInterviewDays(candidate, curriculum), [candidate])
  const questionCount = history.filter((message) => message.role === 'interviewer').length
  const complete = started && questionCount === 8 && history[history.length - 1]?.role === 'candidate'
  const feedback = complete ? buildFeedback(history) : null

  const start = () => { setHistory([makeQuestion(days, 1)]); setStarted(true); setDraft('') }
  const submit = () => {
    if (!draft.trim() || complete) return
    const answer: ChatMessage = { role: 'candidate', content: draft.trim(), score: scoreAnswer(draft) }
    const next = questionCount < 8 ? makeQuestion(days, questionCount + 1, draft.trim()) : null
    setHistory((current) => [...current, answer, ...(next ? [next] : [])]); setDraft('')
  }
  const completed = candidate.missions.filter((mission) => mission.passed).length

  return <main className="shell">
    <header className="topbar"><div className="brand"><span className="mark">S</span><span>signal</span></div><div className="tag">AI ENGINEERING INTERVIEW</div><div className="status"><i /> Session ready</div></header>
    <section className="hero"><div><p className="eyebrow">COHORT ASSESSMENT · 31-DAY AI ENGINEERING</p><h1>Assess depth,<br /><em>not just completion.</em></h1><p className="lede">A structured technical interview calibrated to each candidate’s learning trail, with adaptive follow-ups and an actionable scorecard.</p></div><div className="hero-card"><span>INTERVIEW STANDARD</span><strong>8</strong><p>questions across at least<br />4 curriculum domains</p><div className="rule" /><small>RAG · Vectors · Prompts · Agents · MCP · Deployment</small></div></section>
    <section className="workspace">
      <aside className="panel profile"><label>SELECT CANDIDATE<select value={candidateId} onChange={(event) => { setCandidateId(event.target.value); setStarted(false); setHistory([]) }}>{candidates.map((item) => <option key={item.member.id} value={item.member.id}>{item.member.name} · {item.member.id}</option>)}</select></label>
        <div className="candidate"><div className="avatar">{candidate.member.name.split(' ').map((part) => part[0]).join('').slice(0, 2)}</div><div><h2>{candidate.member.name}</h2><p>{candidate.member.jobRole} · {candidate.member.yearsExperience} yrs experience</p></div></div>
        <dl><div><dt>MISSIONS</dt><dd>{completed}<small> / {candidate.missions.length} recorded</small></dd></div><div><dt>COMMIT DAYS</dt><dd>{candidate.signals.commitDays}<small> / 31</small></dd></div><div><dt>FIRST-TRY</dt><dd>{candidate.signals.missionsFirstTry}<small> completions</small></dd></div></dl>
        <div className="focus"><p>CALIBRATED FOCUS</p>{days.map((day) => <div key={day.day}><span>DAY {day.day}</span><strong>{competencyForDay(day.day)}</strong><small>{day.title}</small></div>)}</div>
      </aside>
      <section className="panel interview"><div className="interview-head"><div><p className="eyebrow">LIVE INTERVIEW</p><h2>{started ? `Question ${Math.min(questionCount, 8)} of 8` : 'Ready when you are'}</h2></div><div className="progress"><span style={{ width: `${questionCount / 8 * 100}%` }} /></div></div>
        {!started ? <div className="empty"><div className="orb">✦</div><h2>Start a tailored interview</h2><p>We will focus on the candidate’s learning signals while ensuring broad technical coverage.</p><button onClick={start}>Begin interview <b>→</b></button></div> : <><div className="messages">{history.map((message, index) => <article key={index} className={`message ${message.role}`}><span>{message.role === 'interviewer' ? 'INTERVIEWER' : candidate.member.name.toUpperCase()}</span><p>{message.content}</p>{message.day && <small>DAY {message.day.day} · {message.competency}</small>}</article>)}</div>{!complete && <div className="composer"><textarea value={draft} onChange={(event) => setDraft(event.target.value)} onKeyDown={(event) => { if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); submit() } }} placeholder="Write your answer… (Enter to submit, Shift+Enter for a new line)" /><button disabled={!draft.trim()} onClick={submit}>Submit <b>↑</b></button></div>}{complete && feedback && <Scorecard score={feedback} />}</>}
      </section>
    </section>
    <footer>LOCAL DEMO MODE · CONNECT <code>/api/interview/start</code> AND <code>/api/interview/answer</code> TO USE A LIVE AI INTERVIEWER</footer>
  </main>
}

function Scorecard({ score }: { score: ReturnType<typeof buildFeedback> }) { return <section className="scorecard"><div><p className="eyebrow">FINAL EVALUATION</p><h2>{score.recommendation}</h2><p className="score"><b>{score.overallScore}</b><span>/100</span></p></div><div className="score-columns"><div><h3>Strengths</h3>{score.strengths.map((text) => <p key={text}>{text}</p>)}</div><div><h3>Next growth areas</h3>{score.gaps.map((text) => <p key={text}>{text}</p>)}</div></div><div className="bars">{Object.entries(score.competencies).filter(([, value]) => value).map(([key, value]) => <div key={key}><span>{key}</span><i><b style={{ width: `${value}%` }} /></i><strong>{value}</strong></div>)}</div></section> }
