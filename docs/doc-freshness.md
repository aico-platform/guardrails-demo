# Documentation freshness & seamless UX

**Key product concern:** documentation and user-facing copy must **always match shipped behavior**. UX must feel **seamless** — no stale README, no internal docs that contradict the product.

Applies to: README, `docs/`, ADRs, agent contracts (`TEAM.md`, rules).

---

## Principles

1. **Docs are part of the deliverable** — not a follow-up ticket. Same PR as code when behavior changes.
2. **Truth over aspiration** — document what **is**, not the roadmap (unless clearly labeled "planned").
3. **Seamless UX** — flows, copy, and install paths work without hidden steps.

---

## PR gate (Level 4+)

Every PR declares **Documentation** status (see PR template):

- **Updated** — list paths touched
- **N/A** — explicit reason (e.g. internal refactor, no user-visible change)

Mechanical check: `.github/workflows/guardrails-pr-check.yml` runs `scripts/check_pr_body.sh` on every PR.
