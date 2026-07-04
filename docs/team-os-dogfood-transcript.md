# Team OS dogfood transcript — charge dry-run on `guardrails-demo`

Real multi-role agent session (Cursor + Guardrails + **Agent Team OS v1.3**) on the payment-retry demo repo. One epic end-to-end through all eight dev-flow stages.

Repo: [aico-platform/guardrails-demo](https://github.com/aico-platform/guardrails-demo)  
Prior Guardrails-only transcript: [`dogfood-transcript.md`](./dogfood-transcript.md)

---

## Setup

This transcript was captured with **`install_team_os.sh --full`** (12 roles) so every dev-flow stage could run as a separate subagent. The demo repo’s **default** install is the 5-role core roster — see [`team-os-installed-roster.md`](./team-os-installed-roster.md).

```bash
git clone https://github.com/aico-platform/guardrails-demo.git
cd guardrails-demo
# Guardrails free edition already installed
bash /path/to/ministry-of-agentic-dev/pack/team-os/scripts/install_team_os.sh --full
pytest -q   # baseline: 6 passed
```

---

## Epic (human)

> Add dry-run mode to `charge_with_retry` so we can validate retry policy before hitting billing. Run the full Team OS flow and ship it.

---

## Role chain

```
pm-planner → ux-designer → staff-architect → staff-security → backend-dev → qa-reviewer → doc-writer → devops-release
```

---

## Stage 1 — pm-planner

**Problem:** `charge_with_retry()` always invokes `charge_fn()`. No safe way to confirm policy settings before a real charge.

**AC:**
1. `charge_with_retry(fn, dry_run=True)` never calls `fn`
2. Invalid policy (`max_attempts <= 0`) raises before any charge path
3. Default `dry_run=False` behavior unchanged
4. Tests + ADR-001 + README

**Risk:** **High** — billing path (`docs/risk-classification.md`)

**Next:** `ux-designer`

---

## Stage 2 — ux-designer

**Recommendation:** keyword-only `dry_run=False` on existing function — one API, shared validation, backward compatible.

| Mode | `charge_fn` called? |
| --- | --- |
| `dry_run=False` | Yes (unchanged) |
| `dry_run=True` | No — policy validated only |

**Next:** `staff-architect`

---

## Stage 3 — staff-architect

**Decision:** `_validate_policy()` helper; ADR-001 at `docs/adr/001-charge-dry-run.md`.

**Tradeoff rejected:** separate `preview_charge()` — would fork validation logic.

**Next:** `staff-security` (High-risk payment path)

---

## Stage 4 — staff-security

| Threat | Mitigation |
| --- | --- |
| Dry-run mistaken for successful charge | Document clearly; no return value implying tx id |
| Invalid policy reaching live path | `_validate_policy` available for future live-path use |
| Billing bypass | Default remains `dry_run=False` |

**Verdict:** Proceed. Compliance level **2** (demo library).

**Next:** `backend-dev`

---

## Stage 5 — backend-dev

### Implementation
- `src/payments/retry.py` — `dry_run` kwarg + `_validate_policy()`
- `tests/payments/test_retry.py` — +2 tests

## Evidence

```bash
$ pytest -q
........                                                                 [100%]
8 passed in 0.02s
```

**Next:** `qa-reviewer`

---

## Stage 6 — qa-reviewer

| AC | Verdict |
| --- | --- |
| Dry-run skips charge | **Ship** — `test_dry_run_skips_charge_fn` |
| Invalid policy rejected | **Ship** — `test_dry_run_rejects_invalid_policy` |
| Regression | **Ship** — all 6 prior tests green |

**Next:** `doc-writer`

---

## Stage 7 — doc-writer

README updated with dry-run example and transcript links. ADR-001 filed.

**Next:** `devops-release`

---

## Stage 8 — devops-release

No deploy pipeline. Release = merge to `main` with pytest evidence.

---

## What this demonstrates

| Guardrails alone ([`dogfood-transcript.md`](./dogfood-transcript.md)) | + Team OS v1.3 (this file) |
| --- | --- |
| Agent stops on High-risk **refactor** | Full **8-role chain** on new feature |
| Single-agent plan + implement | PM → UX → Architect → **Security gate** → Dev → QA → Docs |
| Evidence block | Same + **ADR-001** + role handoffs |

Human described the epic once. Agent announced each `**Role: …**` per `TEAM.md` and rule `16-team-auto-delegate` — no manual subagent picking.

---

## Files touched

| File | Change |
| --- | --- |
| `src/payments/retry.py` | `dry_run` + `_validate_policy` |
| `tests/payments/test_retry.py` | +2 tests |
| `docs/adr/001-charge-dry-run.md` | ADR |
| `TEAM.md`, `.cursor/agents/*`, `docs/*` | Team OS v1.3 install |
| `docs/team-os-dogfood-transcript.md` | This file |
