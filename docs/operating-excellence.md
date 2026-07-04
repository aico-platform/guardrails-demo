# Operating excellence

How Agent Team OS repos stay auditable: decisions, docs, tracking, and compliance — **plugins in the repo**, not a separate platform.

Extends Guardrails (`docs/compliance-levels.md`) and Team OS (`docs/dev-flow.md`).

## Four pillars

| Pillar | Artifact | Primary role |
| --- | --- | --- |
| **Decisions** | `docs/adr/` | `staff-architect`, `pm-planner` |
| **Docs & UX** | README, site, CHANGELOG, `docs/doc-freshness.md` | `doc-writer`, `ux-designer` |
| **Tracking** | GitHub Issues / Projects or Linear | `pm-planner`, `orchestrator` |
| **Tooling context** | `docs/tooling-context.md` | pm-planner, all roles (handoff ids) |
| **Security & compliance** | Policy, risk level, compliance level | `staff-security`, Guardrails rule 04 |

## 1. ADRs

- Template: `docs/adr/000-template.md` (from Guardrails Pro pack)
- Required for non-trivial architecture and irreversible product decisions
- Handoffs link ADR ids; PRs mention `ADR-NNN` in description

## 2. Documentation & UX (always current)

Standard: `docs/doc-freshness.md` (from pack `docs/doc-freshness.md`).

| Type | Location | When updated |
| --- | --- | --- |
| User-facing | README, QUICKSTART, **site/landing** | Same PR as behavior change |
| Engineering | `docs/adr/`, architecture notes | Design / process changes |
| Ops | Runbooks, rollback | `devops-release` |
| Agent contract | `AGENTS.md`, `TEAM.md`, `docs/*.md` | Pack / role changes |
| Onboarding | `tooling-context`, integrations | Tool or org change |

`doc-writer` + `ux-designer`: **must match shipped behavior**; seamless install/onboarding paths. PR **Documentation** section required (CI gate).

## 3. Tracking (GitHub or Linear)

**Every epic:**

1. **Issue/ticket id** in handoff **Context** (`#123`, `LIN-456`)
2. Tasks map to dev-flow stages (Project columns: Ideation → Design → Build → Review → Done)
3. PR title/body: `Fixes #123` or `Refs LIN-456`
4. `pm-planner` creates or updates tracking item at ideation; `doc-writer` closes loop in CHANGELOG

No custom runtime — use `gh` CLI, GitHub UI, Linear MCP, or org MCP when configured in IDE.

**Onboarding:** `bash scripts/init.sh` generates `docs/tooling-context.md` (company, project, active tools). Baseline profiles: `docs/integrations/baseline/`. See ADR-005 / `pack/integrations/README.md`.

**Epic issue template:** `.github/ISSUE_TEMPLATE/epic.md` (when installed from pack).

## 4. Security & compliance

- **Risk classification:** every change (`docs/risk-classification.md`)
- **Compliance level:** self-assessed 1–5 (`docs/compliance-levels.md`)
- **Policy:** optional `docs/ai-coding-policy.md` from template
- **`staff-security`:** threat review at design + gate before prod release (see roster)

**Level 4 target for production repos:** CI enforces PR risk + evidence (`guardrails-pr-check` workflow).

## Dogfooding

Use Guardrails + Team OS to build Guardrails + Team OS:

1. Install pack in repo
2. Run epics through `TEAM.md` roles
3. ADRs for product decisions
4. PRs with Evidence + compliance level claim
5. Capture transcript for marketing/demo

## Self-check (orchestrator / PM)

- [ ] Issue/ticket linked?
- [ ] ADR needed and written or explicitly skipped with reason?
- [ ] Compliance level stated for this change?
- [ ] Security role invoked for High/Critical or prod?
