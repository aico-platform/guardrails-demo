"""Payment retry policy — demo code for AI Coding Guardrails dogfooding."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from payments.backoff import compute_delay_ms


@dataclass
class RetryPolicy:
    max_attempts: int = 3
    base_delay_ms: int = 100

    def should_retry(self, attempt: int, error: Exception) -> bool:
        if attempt >= self.max_attempts:
            return False
        # Only retry transient network-style failures in this demo.
        return isinstance(error, (TimeoutError, ConnectionError))

    def delay_ms(self, attempt: int) -> int:
        return compute_delay_ms(attempt, self.base_delay_ms)


def charge_with_retry(
    charge_fn: Callable[[], None],
    policy: RetryPolicy | None = None,
) -> None:
    """Charge a payment, retrying on transient failures."""
    policy = policy or RetryPolicy()
    attempt = 0
    while True:
        attempt += 1
        try:
            charge_fn()
            return
        except Exception as exc:
            if not policy.should_retry(attempt, exc):
                raise
            # Caller would sleep policy.delay_ms(attempt) in production.
