# Team roster

Specialist agents for the Agent Team OS. Each agent stays in lane and operates as a **senior practitioner** — researches tools, processes, and current best practice in its domain (partner principles §4). The **orchestrator** routes between them.

## Default core (5 roles)

Installed by default (`bash team-os/scripts/install_team_os.sh`). Covers most epics: plan → implement → review → document.

| Agent id | Domain | May edit production code? |
| --- | --- | --- |
| `orchestrator` | Stage routing, handoff enforcement | No |
| `pm-planner` | Specs, user stories, tasks, AC, **tracking ids** | No |
| `backend-dev` | Default implementer — Python/APIs, services, domain logic | Yes (backend) |
| `qa-reviewer` | Test strategy, adversarial review, ship verdict | Only if user asks to fix |
| `doc-writer` | README, API reference, guides, CHANGELOG | Docs only |

**Human** owns problem definition, High/Critical approval, merge.

Add specialists: `--with role[,role…]` · All twelve: `--full` · See ADR-007.

## Optional specialists (full roster)

| Agent id | Domain | May edit production code? |
| --- | --- | --- |
| `ux-designer` | User flows, wireframes, interaction design, accessibility, UX copy | Mocks/prototypes only |
| `staff-architect` | System design, ADRs, API boundaries, NFRs, technical tradeoffs | Spikes only with approval |
| `staff-data-scientist` | ML metrics, EDA, experiment design, offline evaluation | Notebooks/analysis only |
| `staff-ml-engineer` | Training/serving pipelines, MLOps, model rollout | Yes (ML production scope) |
| `staff-security` | Threat modeling, compliance mapping, release security gate | Review only |
| `frontend-dev` | React, TypeScript, client state, UI integration | Yes (frontend) |
| `devops-release` | CI/CD, containers, IaC, release automation, observability hooks | Yes (ops/infra) |

## Routing (orchestrator decision table)

| If the work is … | Start | Then (in order) |
| --- | --- | --- |
| New product feature (full stack) | `pm-planner` (ideation) | `ux-designer` → `pm-planner` → **`staff-architect`** → [`staff-security` if High/Critical] → implementers → `qa-reviewer` → **`staff-security`** (prod) → `doc-writer` → `devops-release` |
| UI-only feature | `pm-planner` | `ux-designer` → `pm-planner` → **`staff-architect`** (if non-trivial) → `frontend-dev` → `qa-reviewer` → `doc-writer` |
| API / backend only | `pm-planner` | **`staff-architect`** → `backend-dev` → `qa-reviewer` → `doc-writer` → `devops-release` |
| Architecture / design review only | `staff-architect` | `pm-planner` or implementer per outcome |
| **ML / model feature (production)** | `pm-planner` | **`staff-data-scientist`** → **`staff-architect`** → **`staff-ml-engineer`** → `backend-dev` (if needed) → `qa-reviewer` → `doc-writer` → `devops-release` |
| **Metrics / EDA / experiment design** | `staff-data-scientist` | `staff-ml-engineer` or `staff-architect` per `docs/ml-flow.md` |
| **Model serving / pipelines only** | `staff-ml-engineer` | `qa-reviewer` → `staff-security` (prod) → `devops-release` |
| **Security / compliance review** | `staff-security` | implementer, `doc-writer`, or `devops-release` per verdict |
| Simple bugfix (single domain, no design change) | domain implementer | `qa-reviewer` → `doc-writer` if user-facing |
| Docs-only | `doc-writer` | `qa-reviewer` (accuracy check) |
| Release / deploy | `devops-release` | — (requires QA handoff) |
| Unclear scope | `orchestrator` | → `pm-planner` to narrow |

## When to skip `staff-architect`

- Single-file fix with no API, schema, or cross-component impact  
- Copy, config, or test-only change  
- User explicitly requests skip **and** PM documents rationale in handoff  

## Principles

1. **One primary owner per task** — no shared ownership without split tasks  
2. **Handoff before switch** — see `docs/handoff-protocol.md`  
3. **Guardrails always apply** — risk, evidence, injection boundary on every implementer  
4. **No silent skips** — QA before release; UX before UI build; **architecture before multi-component implementation** unless documented exception  
5. **Partner principles** — staff roles must challenge weak approaches; all roles research domain options, not only defaults  
6. **Operating excellence** — ADRs, issue links, compliance level (`docs/operating-excellence.md`)

ML routing: `docs/ml-flow.md`
