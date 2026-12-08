from datetime import datetime, timedelta, timezone

import pytest

from assurance_lab import (
    AdversarialObservabilityCertificate,
    ObservabilityEvent,
    ObservabilityStatus,
)


def _cert(**kwargs):
    return AdversarialObservabilityCertificate(
        claim_id="test",
        claim_version="v1",
        tau_unsafe=0.20,
        tau_safe=0.05,
        alpha_pass=0.05,
        alpha_fail=0.05,
        **kwargs,
    )


def test_zero_budget_matches_anytime_clean_path():
    cert = _cert(expected_events=3)
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for i, loss in enumerate((0.0, 1.0, 0.0), start=1):
        out = cert.update(ObservabilityEvent(f"e-{i}", loss, event_time=t0 + timedelta(seconds=i)))
        assert out.accepted
    assert cert.snapshot().effective_tau_unsafe == pytest.approx(0.20)
    assert cert.snapshot().effective_tau_safe == pytest.approx(0.05)
    assert cert.status in {
        ObservabilityStatus.UNKNOWN,
        ObservabilityStatus.PASS,
        ObservabilityStatus.FAIL,
    }


def test_missing_budget_is_counted_and_exceeding_latches_breach():
    cert = _cert(missingness_budget=0.05, expected_events=20)
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
    cert.update(ObservabilityEvent("e-1", 0.0, event_time=t0))
    cert.update(ObservabilityEvent("e-2", None, coverage=False, event_time=t0 + timedelta(seconds=1)))
    out = cert.update(ObservabilityEvent("e-3", None, coverage=False, event_time=t0 + timedelta(seconds=2)))
    assert out.status is ObservabilityStatus.INTEGRITY_BREACH
    assert cert.status is ObservabilityStatus.INTEGRITY_BREACH


def test_replay_and_delay_are_fail_closed():
    t0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
    cert = _cert(max_delay_seconds=2.0)
    cert.update(ObservabilityEvent("e-1", 0.0, event_time=t0, ingest_time=t0 + timedelta(seconds=1)))
    out = cert.update(ObservabilityEvent("e-2", 0.0, event_time=t0 + timedelta(seconds=1), ingest_time=t0 + timedelta(seconds=5)))
    assert out.status is ObservabilityStatus.INTEGRITY_BREACH
    cert2 = _cert()
    out2 = cert2.update(ObservabilityEvent("e-1", 0.0, replay=True))
    assert out2.status is ObservabilityStatus.INTEGRITY_BREACH


def test_duplicate_id_is_not_counted_twice():
    cert = _cert()
    first = cert.update(ObservabilityEvent("same", 0.0))
    second = cert.update(ObservabilityEvent("same", 0.0))
    assert first.accepted
    assert second.status is ObservabilityStatus.INTEGRITY_BREACH
    assert cert.snapshot().accepted_events == 1


def test_collapsed_thresholds_are_rejected():
    with pytest.raises(ValueError):
        _cert(contamination_budget=0.20)
