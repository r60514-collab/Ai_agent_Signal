# Signal — AI Engineering Interview

A React + TypeScript prototype for a cohort-aware technical interview. It reads the supplied `curriculum.json` and `candidates.json`, selects four tailored curriculum focus areas, asks eight adaptive questions, and produces a structured competency scorecard.

## Run locally

Install Node.js 20+ first, then run:

```bash
npm install
npm run dev
```

The current environment does not have Node.js or npm installed, so dependency installation and a production build must be run after Node is available.

## Live API integration

The UI currently runs a deterministic local interview engine so it is immediately demoable. To connect a model-backed backend, replace the calls to `makeQuestion`, `scoreAnswer`, and `buildFeedback` in `src/App.tsx` with your API adapter for:

- `POST /api/interview/start`
- `POST /api/interview/answer`

Keep server-side provider credentials in environment variables; never include them in the React client.
