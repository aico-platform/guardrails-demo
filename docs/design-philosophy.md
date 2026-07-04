# Design philosophy — plugins, not a runtime

Agent Team OS is a **native IDE plugin pack**. Primary delivery is **`TEAM.md`** — one base prompt for all roles, routing, handoffs, and auto-chaining.

## Primary model

| Artifact | Purpose |
| --- | --- |
| `TEAM.md` | All roles, routing, handoffs |
| `docs/operating-excellence.md` | ADRs, tracking, compliance |
| Guardrails pack | Risk, evidence, partner principles |

## Optional IDE files

`.cursor/agents/`, rule `16`, skills — enhancements only.

## No custom runtime

Auto-delegation uses IDE subagents or same-thread role switch (`docs/auto-delegation.md`).

## Dogfood

Use this pack to build this pack — ADRs, Level 4 CI, Team roles on every epic.
