# Development flow — ideation to release

Every initiative traverses these stages. The **orchestrator** enforces order; specialists may loop backward with an explicit handoff (e.g. QA → backend-dev → QA).

## Stages

| # | Stage | Primary agent | Entry criteria | Exit artifacts | Gate |
| --- | --- | --- | --- | --- | --- |
| 1 | **Ideation** | `pm-planner` | User describes problem or opportunity | Problem statement, success metrics, non-goals, rough scope | Human confirms direction |
| 2 | **UX / Mock** | `ux-designer` | Ideation approved; UI involved | User flows, wireframe spec, a11y notes, copy deck | PM + human sign-off on UX |
| 3 | **Planning** | `pm-planner` | UX approved (or N/A for backend-only) | Spec, task list, owners, acceptance criteria, risk summary | Plan approved |
| 4 | **Architecture** | `staff-architect` | Plan approved; non-trivial / multi-component work | Component design, interfaces, ADRs, NFR notes, **Recommendation** | Design reviewable by implementers |
| 5 | **Implementation** | `backend-dev` / `frontend-dev` | Architecture handoff (or skip documented for trivial work) | Code, tests, evidence (per guardrails) | All tasks done; CI green locally |
| 6 | **QA** | `qa-reviewer` | Implementation handoff complete | Findings table, ship verdict | Verdict: ship / fix / escalate |
| 7 | **Documentation** | `doc-writer` | QA ship or ship-with-notes | Updated README, API docs, CHANGELOG | Docs match shipped behavior |
| 8 | **Release** | `devops-release` | QA + security (prod) passed; docs updated | Deploy steps, rollback plan, release tag | Human approves prod deploy |

## Security gates (`staff-security`)

Not separate stage numbers — mandatory **checkpoints**:

| When | Action |
| --- | --- |
| After architecture, **High/Critical** scope | Design threat review before implementation |
| After QA, **production / PII / auth / billing** | Compliance gate before docs + release |
| Low risk, no prod | Skip with documented note in handoff |

See `docs/operating-excellence.md`.

## When to skip or merge stages

| Situation | Adjustment |
| --- | --- |
| Backend-only bugfix | Skip UX (2) and Architecture (4) when no design change; minimal plan → fix → QA |
| Copy-only change | Skip UX mock depth and architecture |
| Hotfix | Orchestrator documents exception; QA may be abbreviated but never skipped for prod |
| Spike / POC | Stop after Architecture or Implementation; no release without new plan |
| Trivial single-file change | Skip stage 4 with PM/orchestrator note in handoff |
| **ML / data science** | See `docs/ml-flow.md` — DS before ML eng for new models; QA checks eval evidence |

## ML / data path

When models or datasets are in scope, insert after Planning (or parallel to Architecture):

**`staff-data-scientist`** → **`staff-architect`** (ML subsystem) → **`staff-ml-engineer`** → implementers → QA → docs → release.

Full detail: `docs/ml-flow.md`.

## Loop-backs (explicit handoffs required)

- QA → implementer (fixes needed)
- Implementer → `staff-architect` (design gap discovered)
- Implementer → `pm-planner` (scope change)
- `staff-architect` → `pm-planner` (requirements insufficient)
- UX → ideation (wrong problem)
- devops-release → QA (deploy verification failed)
- Implementer → `staff-ml-engineer` (production ML gap)
- `staff-ml-engineer` → `staff-data-scientist` (metrics/eval insufficient)

## Human approval checkpoints (mandatory)

1. After **Ideation** — before UX spend  
2. After **UX** — before architecture/implementation  
3. After **Architecture** — before implementation on High/Critical or irreversible design  
4. **High/Critical** risk changes — before code (per guardrails)  
5. **Production deploy** — devops-release waits for explicit human "deploy"

## Orchestrator responsibilities

- State current stage and why  
- Refuse to skip QA or release gates without documented exception in handoff **Assumptions**  
- Route **Next agent** to exactly one specialist  
- Never implement production code or docs (mediator only)
