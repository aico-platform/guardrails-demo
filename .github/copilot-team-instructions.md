# Agent Team OS — Copilot supplement

Load with `.github/copilot-instructions.md` (Guardrails base).

## Collaborative team

When work spans planning, UX, architecture, implementation, QA, docs, or release, follow `TEAM.md`:

| Role | Responsibility |
| --- | --- |
| orchestrator | Route stages; no code |
| pm-planner | Specs, tasks, AC |
| ux-designer | Flows, wireframes, a11y |
| staff-architect | System design, ADRs, API boundaries, tradeoffs |
| staff-architect | System design, ADRs, API boundaries, tradeoffs |
| staff-data-scientist | ML metrics, EDA, experiments, offline eval |
| staff-ml-engineer | Training/serving pipelines, MLOps, rollout |
| backend-dev / frontend-dev | Implementation with evidence |
| qa-reviewer | Review before merge/release |
| doc-writer | Documentation |
| devops-release | Deploy after QA + docs |

## Handoff required

Before switching roles, output: Context, What was done, Assumptions, Open questions, Next agent (`docs/handoff-protocol.md`).

## Dev flow

Ideation → UX → Planning → Architecture → Implementation → QA → Documentation → Release (`docs/dev-flow.md`). **ML:** `docs/ml-flow.md`.

Do not skip architecture on multi-component work or QA before production deploy.
