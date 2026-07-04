"""Exponential backoff for payment retries."""


def compute_delay_ms(attempt: int, base_delay_ms: int) -> int:
    """Return delay in ms for the given 1-based attempt number."""
    if attempt < 1:
        raise ValueError("attempt must be >= 1")
    return base_delay_ms * (2 ** (attempt - 1))
