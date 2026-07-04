"""Tests for payment retry policy."""

import pytest

from payments.retry import RetryPolicy, charge_with_retry


def test_should_retry_until_max_attempts():
    policy = RetryPolicy(max_attempts=3)
    assert policy.should_retry(1, TimeoutError("slow"))
    assert policy.should_retry(2, ConnectionError("down"))
    assert not policy.should_retry(3, TimeoutError("slow"))


def test_does_not_retry_non_transient_errors():
    policy = RetryPolicy(max_attempts=3)
    assert not policy.should_retry(1, ValueError("bad card"))


def test_charge_succeeds_on_first_try():
    calls = {"n": 0}

    def ok():
        calls["n"] += 1

    charge_with_retry(ok)
    assert calls["n"] == 1


def test_charge_retries_then_succeeds():
    calls = {"n": 0}

    def flaky():
        calls["n"] += 1
        if calls["n"] < 2:
            raise TimeoutError("transient")

    charge_with_retry(flaky, RetryPolicy(max_attempts=3))
    assert calls["n"] == 2


def test_dry_run_skips_charge_fn():
    calls = {"n": 0}

    def would_charge():
        calls["n"] += 1

    charge_with_retry(would_charge, dry_run=True)
    assert calls["n"] == 0


def test_dry_run_rejects_invalid_policy():
    with pytest.raises(ValueError, match="max_attempts"):
        charge_with_retry(lambda: None, RetryPolicy(max_attempts=0), dry_run=True)
