"""Tests for backoff calculator."""

import pytest

from payments.backoff import compute_delay_ms


def test_exponential_backoff():
    assert compute_delay_ms(1, 100) == 100
    assert compute_delay_ms(2, 100) == 200
    assert compute_delay_ms(3, 100) == 400


def test_rejects_invalid_attempt():
    with pytest.raises(ValueError, match="attempt must be >= 1"):
        compute_delay_ms(0, 100)
