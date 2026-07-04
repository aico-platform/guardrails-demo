# ADR-001: Charge dry-run mode

## Status

Accepted

## Context

Callers of `charge_with_retry()` need to validate retry policy settings before invoking a real billing charge. The payment path is billing-adjacent and classified **High** risk in this demo repo.

## Decision

Add keyword-only `dry_run: bool = False` to `charge_with_retry()`.

When `dry_run=True`:

- Validate `RetryPolicy` (`max_attempts > 0`, `base_delay_ms > 0`)
- Return without calling `charge_fn`

Live path unchanged when `dry_run=False` (default).

## Consequences

- **Positive:** Safe policy preview; no charge side effects
- **Negative:** Dry-run does not simulate retry loop timing — only policy validation
- **Follow-up:** Could add structured preview result if UI needs more detail

## References

- Team OS dogfood epic #1
- `src/payments/retry.py`
