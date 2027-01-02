from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from uuid import uuid4

import pytest

from backend.arani.identity.http import unique_fields
from backend.arani.identity.policy import (
    ABSOLUTE, BOOTSTRAP, IDLE, ORIGIN, RETENTION, WORKSPACE, Keys, active_grant,
    exact_origin, live_session, live_workspace, new_credential, valid_credential,
)


def test_credentials_are_opaque_and_purpose_separated():
    key = Keys(b"a" * 32, b"b" * 32, b"c" * 32)
    first, second = new_credential(), new_credential()
    sid = uuid4()
    assert valid_credential(first) and valid_credential(second) and first != second
    digest = key.entry_digest(first)
    assert len(digest) == 32 and digest != key.session_digest(first)
    csrf = key.csrf_value(sid, first)
    assert csrf == key.csrf_value(sid, first)
    assert csrf != key.csrf_value(uuid4(), first)
    assert csrf != key.csrf_value(sid, second)
    assert key.correct_csrf(key.csrf_digest(csrf), csrf)
    assert not key.correct_csrf(key.csrf_digest(csrf), first)
    with pytest.raises(ValueError, match="separate"):
        Keys(b"a" * 32, b"a" * 32, b"c" * 32)


def test_policy_expires_at_exact_boundaries():
    current = datetime(2030, 1, 1, tzinfo=UTC)
    assert (BOOTSTRAP, IDLE, ABSOLUTE, WORKSPACE, RETENTION) == (
        timedelta(minutes=10), timedelta(minutes=20), timedelta(minutes=90),
        timedelta(hours=24), timedelta(days=7),
    )
    scope = SimpleNamespace(state="active", classification="synthetic", created_at=current)
    assert live_workspace(scope, current + WORKSPACE - timedelta(microseconds=1))
    assert not live_workspace(scope, current + WORKSPACE)
    scope.state = "retired"
    assert not live_workspace(scope, current)
    session = SimpleNamespace(revoked_at=None, idle_until=current + IDLE, absolute_until=current + ABSOLUTE)
    assert live_session(session, current)
    assert not live_session(session, current + IDLE)
    session.idle_until = session.absolute_until
    assert not live_session(session, current + ABSOLUTE)
    session.revoked_at = current
    assert not live_session(session, current)


def test_grants_are_deny_by_default_when_expired_or_revoked():
    current = datetime(2030, 1, 1, tzinfo=UTC)
    assert not active_grant(SimpleNamespace(revoked_at=None, expires_at=current), current)
    assert not active_grant(SimpleNamespace(revoked_at=current, expires_at=None), current)
    assert active_grant(SimpleNamespace(revoked_at=None, expires_at=None), current)


def test_origin_and_json_are_exact():
    assert exact_origin([ORIGIN], required=True)
    assert exact_origin([], required=False)
    for origin in ([], [ORIGIN, ORIGIN], ["https://localhost:8443"], ["http://127.0.0.1:8443"], ["https://127.0.0.1"]):
        assert not exact_origin(origin, required=True)
    with pytest.raises(ValueError, match="Duplicate"):
        unique_fields([("key", 1), ("key", 1)])
