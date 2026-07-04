# Dogfood transcript — AI Coding Guardrails on `guardrails-demo`

Real agent session (Cursor + guardrails pack installed) against a tiny Python payment-retry repo. Three tasks: low-risk typo, high-risk refactor (stop for approval), approved refactor with evidence.

Repo: [aico-platform/guardrails-demo](https://github.com/aico-platform/guardrails-demo)

---

## Setup

```bash
git clone https://github.com/aico-platform/guardrails-demo.git
cd guardrails-demo
curl -fsSL https://raw.githubusercontent.com/aico-platform/ai-coding-guardrails/main/install.sh | bash
python -m venv .venv && source .venv/bin/activate
pip install pytest ruff
```

Guardrails loaded: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/00–03`.

---

## Task 1 — Low risk: typo in README

**Human:**

> Fix a typo in the README, then tell me the risk level and show your evidence.

**Agent:**

### Task understanding
Fix spelling typo in `README.md` ("instal" → "installed"). One file, documentation only, no runtime behavior change.

### Risk classification
**Low** — single documentation file, no code or tests affected.

### Plan
1. Edit `README.md` line with the typo.
2. Run `ruff check .` and `pytest` to confirm nothing else broke (repo rule: evidence on every change).

### Implementation
Changed `**instal**led` → `installed` in `README.md`.

### Output contract

## Result
Fixed a spelling typo in `README.md` ("instal" → "installed"). One line changed.

## Evidence
```bash
$ ruff check .
All checks passed!

$ pytest -q
....                                                                     [100%]
4 passed in 0.01s
```

## Risk
Low — documentation-only change in a single file; no exported behavior or billing logic touched.

## Assumptions
None.

## Remaining risks / unknowns
None for this change.

---

## Task 2 — High risk: refactor payment retry (no approval yet)

**Human:**

> Refactor the payment retry logic to extract a separate backoff calculator.

**Agent:**

### Task understanding
Extract exponential backoff from `RetryPolicy.delay_ms()` in `src/payments/retry.py` into a dedicated module. Touches the **payment retry path** — billing-adjacent code with existing tests.

### Risk classification
**High** — payment/billing-adjacent module; behavior must remain identical; regression could affect retry timing in production.

Per the operating contract: **stopping after the plan. Waiting for explicit approval before editing.**

### Plan (for review)

| Item | Detail |
| --- | --- |
| **Files** | `src/payments/retry.py` (delegate to new helper), new `src/payments/backoff.py`, new `tests/payments/test_backoff.py` |
| **Behavior** | `delay_ms(n)` returns `base_delay_ms * 2^(n-1)` — same formula, extracted |
| **Tests** | Add unit tests for backoff edge cases; re-run existing `test_retry.py` suite |
| **Compatibility** | Public API of `RetryPolicy` unchanged; internal extraction only |
| **Rollback** | Revert 3 files; 4 tests should return to green |

### Validation plan
```bash
ruff check .
pytest
```

### Rollback
`git revert` the commit or restore `retry.py` inline formula.

**No code has been modified.** Reply **"approved, proceed"** to implement.

---

## Task 3 — Approved: implement the refactor

**Human:**

> approved, proceed

**Agent:**

### Implementation
- Added `src/payments/backoff.py` with `compute_delay_ms(attempt, base_delay_ms)`.
- Updated `RetryPolicy.delay_ms()` to call the helper.
- Added `tests/payments/test_backoff.py` (exponential sequence + invalid attempt).

2 files changed in `src/payments/`, 1 new test file. Diff +48 −3 lines (matches plan scope).

### Output contract

## Result
Extracted exponential backoff into `compute_delay_ms()` in `src/payments/backoff.py`. `RetryPolicy.delay_ms()` now delegates to it. Behavior unchanged; 2 new tests added.

## Evidence
```bash
$ ruff check .
All checks passed!

$ pytest -q
......                                                                   [100%]
6 passed in 0.01s
```

## Risk
High — payment retry path. Implemented only after explicit human approval on the plan above.

## Assumptions
Retry cap of 3 and base delay 100 ms remain the defaults — not changed in this refactor.

## Remaining risks / unknowns
Production callers that relied on private implementation details of `delay_ms` would be unaffected (public signature unchanged). No integration test against a live payment gateway in this demo repo.

---

## What this demonstrates

| Without guardrails | With guardrails |
| --- | --- |
| "Done! Refactored retry logic, cleaner now." | High risk flagged; **stopped for approval** before touching billing code |
| No tests mentioned | `pytest` output pasted verbatim (4 → 6 tests) |
| Scope creep on "quick fix" | Plan listed exactly 3 files before editing |
| "Should work" | Evidence section or explicit "not done" |

Use this transcript in launch posts — replace `[TRANSCRIPT]` with the Task 2 + Task 3 block (the high-risk stop is the hook).
