# Human–agent team metaprocess

How human engineers and AI agents work as one team: **humans own problems and decisions**; **agents assist, plan, build, and verify** inside a shared, adaptable process.

Install with Team OS; extends Guardrails. **Related:** `docs/operating-excellence.md`, `docs/dev-flow.md`, `TEAM.md`.

---

## Problem this solves

Teams use AI coding tools **bluntly**: no shared definition of done, inconsistent quality, policies ignored, everyone prompts differently. Agents amplify whatever process exists — including chaos.

**Goal:** Standardize *behavior* and *artifacts*, not tools. Humans stay accountable; agents become a **disciplined extension** of the team.

---

## Three layers

| Layer | What it is | Artifacts | Who owns it |
| --- | --- | --- | --- |
| **1. Contract** | How every agent advises and executes | Partner principles, operating contract, output format | All roles, every task |
| **2. SDLC path** | Staged work from problem → release | `TEAM.md`, dev-flow, handoffs, role routing | Orchestrator + specialists |
| **3. Org policy** | Company rules the repo enforces | Compliance level, ADRs, policy template, CI gates, **`docs/tooling-context.md`** | Eng lead + security |

Layers stack: contract always on; path adapts to task size; org policy configures gates.

---

## Fixed gates vs flexible path

**Non-negotiable (gates):**

| Gate | When | Human role |
| --- | --- | --- |
| Material unknown | Scope/architecture/risk unclear | Answer **one** focused question or approve Assumptions |
| Risk classified | Before non-trivial edits | — (agent); human approves **High/Critical** |
| Evidence | Before “done” | Review evidence in PR |
| **Docs & UX** | User-visible or dev-doc behavior change | Same PR: **Updated** paths or justified **N/A** (CI) |
| Handoff | Every role/stage switch | Optional read; blocking items only |
| Security / compliance | High/Critical or prod/PII | `staff-security` + human for prod |
| Ship verdict | Before merge/release | Human merges; QA advises |

**Flexible (routing):** Which stages run (UX, architect, ML path, doc depth). Short paths for bugfixes; full path for epics. See `docs/dev-flow.md`.

---

## Core team (default)

Most work uses **five agent roles + human**, not twelve:

```
Human (problem, approval, merge)
    ↑
orchestrator → pm-planner → implementer → qa-reviewer → doc-writer
                    ↓              ↑
              staff-architect (when non-trivial)
              staff-security (when High/Critical or prod)
```

**Optional specialists** (context-driven): `ux-designer`, `staff-data-scientist`, `staff-ml-engineer`, `devops-release`. Full roster: `docs/team-roster.md`.

---

## Human vs agent responsibilities

| Human | Agent team |
| --- | --- |
| Identify problems worth solving | Research domain, repo, options |
| Set constraints, policy, appetite for risk | Plan, classify risk, recommend tradeoffs |
| Approve High/Critical and prod | Implement within approved scope |
| Merge, deploy, own outcomes | Produce evidence, docs, handoffs |
| Adapt process per context | Follow process; propose exceptions in handoff |

Agents are **assistant and builder** of the *shaped* solution — not autonomous owners of product direction.

---

## Metaprocess loop (one epic)

```
1. Human describes outcome (epic issue #N)
2. pm-planner: problem, AC, tracking id in handoff
3. [ux-designer] if UI
4. [staff-architect + ADR] if non-trivial
5. [staff-security] if High/Critical
6. implementer(s): minimal diff + evidence
7. qa-reviewer: verdict
8. doc-writer: docs match shipped behavior
9. [devops-release] if deploy
10. Human: merge / release
```

Describe the epic **once**; `TEAM.md` + rule `16-team-auto-delegate` route roles.

---

## Artifacts (operating excellence)

| Pillar | Location |
| --- | --- |
| **Decisions** | `docs/adr/` |
| **Docs & UX** | README, site, `docs/doc-freshness.md`, runbooks |
| **Tracking** | GitHub Issues / Projects or Linear |
| **Compliance** | Policy template, CI gates (Level 4) |

Use `.github/ISSUE_TEMPLATE/epic.md`. PRs reference epic ids, `ADR-NNN`, and **Documentation** status.

---

## Adaptability rules

1. **Skip stages with documented rationale** in handoff (orchestrator or pm-planner).
2. **Never skip** contract, evidence, or High/Critical approval.
3. **Compliance level** self-assessed per repo (`docs/compliance-levels.md`).
4. **Process changes** → ADR + update this doc.
5. **Tooling changes** → re-run `bash scripts/init.sh`; append evolution log in `docs/tooling-context.md`.

---

## Dogfood on your repo

1. Install Guardrails + Team OS.
2. Add `docs/human-agent-team-metaprocess.md` (this file) and epic template.
3. Open epics on a Project board; PRs with Risk + Evidence.
4. Use the product to build the product — see [guardrails-demo](https://github.com/aico-platform/guardrails-demo) transcripts.
