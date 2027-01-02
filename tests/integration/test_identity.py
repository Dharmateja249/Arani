"""Run only against the explicit IMP-02 PostgreSQL and HTTPS profile."""

from concurrent.futures import ThreadPoolExecutor, wait
import json
from threading import Barrier, Event
from uuid import UUID, uuid4

import httpx
import psycopg
import pytest

from backend.arani.identity.policy import COOKIE, ORIGIN, new_credential
from backend.arani.profile import local_profile
from backend.arani.settings import PRIVATE, private_secret
from scripts.local.identity import MANIFEST, local_operator

BASE = "/api/v1/session"
MUTATION = {"Origin": ORIGIN}
BROWSER = {"X-Arani-Client": "browser"}
pytestmark = pytest.mark.skipif(local_profile().name not in {"imp02", "imp02c"}, reason="Requires IMP-02 isolation")


def db(role="migrator"):
    secret = private_secret(PRIVATE / f"{'migration' if role == 'migrator' else 'runtime'}.secret")
    return psycopg.connect(host="127.0.0.1", port=55432, dbname="arani_foundation",
                           user=f"arani_{role}", password=secret.get_secret_value(), connect_timeout=2)


def client():
    import ssl
    context = ssl.create_default_context(cafile=str(PRIVATE / "localhost.pem"))
    return httpx.Client(base_url=ORIGIN, verify=context, trust_env=False, timeout=4)


@pytest.fixture
def scopes():
    manifest = json.loads(MANIFEST.read_text())
    with local_operator() as (operator, _):
        first = operator.seed(manifest)
        second = operator.seed(manifest)
        try:
            yield operator, manifest, first, second
        finally:
            operator.retire(first[0])
            operator.retire(second[0])


def bootstrap(browser, value, headers=MUTATION):
    return browser.post(BASE + "/bootstrap", json={"bootstrap_credential": value}, headers=headers)


def cookie_header(browser):
    return {"Cookie": f"{COOKIE}={browser.cookies.get(COOKIE)}"}


def switch(browser, target, csrf, *, headers=None):
    return browser.post(BASE + "/switch", json={"target_actor_id": str(target)},
                        headers=MUTATION | {"X-CSRF-Token": csrf} | (headers or {}))


def role(view, label):
    return next(entry["actor_id"] for entry in view["permitted_switch_targets"] if entry["label"] == label)


def audit_count(workspace, kind):
    with db() as conn:
        return conn.execute("SELECT count(*) FROM arani.audit_event WHERE workspace_id=%s AND event_kind=%s",
                            (workspace, kind)).fetchone()[0]


def test_https_entry_contract_and_security_headers(scopes):
    _, _, first, _ = scopes
    with client() as browser:
        route = BASE + "/bootstrap"
        assert bootstrap(browser, first[1], {}).status_code == 403
        assert bootstrap(browser, first[1], {"Origin": "https://localhost:8443"}).status_code == 403
        assert bootstrap(browser, first[1], [("Origin", ORIGIN), ("Origin", ORIGIN)]).status_code == 403
        assert browser.post(route, content=b'{}', headers=MUTATION).status_code == 415
        assert browser.post(route, content=" " * 65537,
                            headers=MUTATION | {"Content-Type": "application/json"}).status_code == 413
        assert browser.post(route, content='{"a":"b","a":"c"}',
                            headers=MUTATION | {"Content-Type": "application/json"}).status_code == 400
        assert browser.post(route, json={"unknown": True}, headers=MUTATION).status_code == 422
        assert bootstrap(browser, new_credential()).status_code == 401
        entered = bootstrap(browser, first[1])
        assert entered.status_code == 201
        assert entered.headers["cache-control"] == "no-store"
        cookie = entered.headers["set-cookie"]
        assert cookie.startswith(COOKIE + "=")
        flags = {part.strip().lower() for part in cookie.split(";")[1:]}
        assert {"secure", "httponly", "samesite=strict", "path=/"} <= flags
        assert not any(flag.startswith("domain=") for flag in flags)
        view = entered.json()
        assert set(view) == {"actor_id", "actor_label", "actor_kind", "synthetic", "permitted_switch_targets",
                             "expires_at", "csrf_token"}
        assert view["actor_kind"] == "evaluator" and view["synthetic"] is True
        assert len(view["permitted_switch_targets"]) == 4
        assert browser.cookies.get(COOKIE) not in entered.text
        current = browser.get(BASE, headers=BROWSER)
        assert current.status_code == 200 and current.json() == view
        assert current.headers["cache-control"] == "no-store"
        assert browser.get(BASE).status_code == 403
        assert browser.get(BASE, headers=BROWSER | {"Sec-Fetch-Site": "cross-site"}).status_code == 403
        assert browser.get(BASE, headers=BROWSER | {"Origin": "https://localhost:8443"}).status_code == 403
        duplicate = cookie_header(browser)["Cookie"]
        assert browser.get(BASE, headers=BROWSER | {"Cookie": duplicate + "; " + duplicate}).status_code == 401
        assert bootstrap(browser, first[1]).status_code == 401
        assert audit_count(first[0], "entry") == 1


def test_switch_logout_and_denials_leave_state_unchanged(scopes):
    _, _, first, second = scopes
    with client() as left, client() as right:
        original = bootstrap(left, first[1]).json()
        other = bootstrap(right, second[1]).json()
        student = role(original, "Fictional student")
        foreign = role(other, "Fictional student")
        assert left.post(BASE + "/switch", json={"target_actor_id": student}, headers=MUTATION).status_code == 403
        assert switch(left, student, new_credential()).status_code == 403
        assert left.post(BASE + "/switch", json={"target_actor_id": student}, headers=[
            ("Origin", ORIGIN), ("X-CSRF-Token", original["csrf_token"]),
            ("X-CSRF-Token", original["csrf_token"]),
        ]).status_code == 403
        assert switch(left, foreign, original["csrf_token"]).status_code == 404
        assert switch(left, uuid4(), original["csrf_token"]).status_code == 404
        assert audit_count(first[0], "switch") == 0
        old_cookie = cookie_header(left)
        changed = switch(left, student, original["csrf_token"])
        assert changed.status_code == 200
        view = changed.json()
        assert view["actor_id"] == student and view["actor_kind"] == "student"
        assert view["csrf_token"] != original["csrf_token"] and cookie_header(left) != old_cookie
        assert left.get(BASE, headers=BROWSER | old_cookie).status_code == 401
        assert switch(left, student, original["csrf_token"]).status_code == 403
        with db() as conn:
            rows = conn.execute("""
                SELECT controller_id,actor_id,absolute_until,revoked_at
                FROM arani.session WHERE workspace_id=%s ORDER BY created_at
            """, (first[0],)).fetchall()
            assert len(rows) == 2
            assert rows[0][0] == rows[1][0] == UUID(original["actor_id"])
            assert rows[1][1] == UUID(student) and rows[0][2] == rows[1][2]
            assert rows[0][3] is not None and rows[1][3] is None
        current = cookie_header(left)
        logout = left.post(BASE + "/logout", headers=MUTATION | {"X-CSRF-Token": view["csrf_token"]})
        assert logout.status_code == 204 and not logout.content and "Max-Age=0" in logout.headers["set-cookie"]
        assert left.get(BASE, headers=BROWSER | current).status_code == 401
        assert right.get(BASE, headers=BROWSER).status_code == 200


def test_concurrent_bootstrap_and_rotation_commit_once(scopes):
    _, _, first, _ = scopes
    barrier = Barrier(2)

    def enter():
        with client() as browser:
            barrier.wait(timeout=3)
            result = bootstrap(browser, first[1])
            return result.status_code, result.json(), cookie_header(browser) if result.status_code == 201 else {}

    with ThreadPoolExecutor(max_workers=2) as pool:
        tickets = [pool.submit(enter) for _ in range(2)]
        outcomes = [ticket.result() for ticket in tickets]
        assert sorted(result[0] for result in outcomes) == [201, 401]
        _, view, cookie = next(result for result in outcomes if result[0] == 201)

        def rotate():
            with client() as browser:
                barrier.wait(timeout=3)
                return switch(browser, role(view, "Fictional student"), view["csrf_token"], headers=cookie).status_code

        tickets = [pool.submit(rotate) for _ in range(2)]
        assert sorted(ticket.result() for ticket in tickets) == [200, 401]
    assert audit_count(first[0], "entry") == 1 and audit_count(first[0], "switch") == 1
    with db() as conn:
        assert conn.execute("SELECT count(*) FROM arani.session WHERE workspace_id=%s AND revoked_at IS NULL",
                            (first[0],)).fetchone() == (1,)


@pytest.mark.parametrize("kind", ["bootstrap", "idle", "absolute", "workspace"])
def test_server_time_expiry_and_maintenance(scopes, kind):
    operator, _, first, _ = scopes
    with client() as browser:
        if kind != "bootstrap":
            assert bootstrap(browser, first[1]).status_code == 201
        with db() as conn:
            if kind == "bootstrap":
                conn.execute("""UPDATE arani.workspace SET created_at=now()-interval '20 minutes',
                              bootstrap_expires_at=now()-interval '1 second' WHERE id=%s""", (first[0],))
            if kind == "idle":
                conn.execute("""UPDATE arani.session SET created_at=now()-interval '30 minutes',
                              idle_until=now()-interval '1 second' WHERE workspace_id=%s""", (first[0],))
            if kind == "absolute":
                conn.execute("""UPDATE arani.session SET created_at=now()-interval '2 hours',
                              idle_until=now(),absolute_until=now() WHERE workspace_id=%s""", (first[0],))
            if kind == "workspace":
                conn.execute("UPDATE arani.workspace SET created_at=now()-interval '24 hours' WHERE id=%s", (first[0],))
        assert (bootstrap(browser, first[1]) if kind == "bootstrap" else browser.get(BASE, headers=BROWSER)).status_code == 401
        operator.maintain(first[0])
        with db() as conn:
            row = conn.execute("SELECT bootstrap_digest IS NULL,state FROM arani.workspace WHERE id=%s",
                               (first[0],)).fetchone()
            assert row == (True, "retired" if kind == "workspace" else "active")
            assert conn.execute("SELECT count(*) FROM arani.session WHERE workspace_id=%s", (first[0],)).fetchone() == (0,)


def test_idle_touch_is_guarded_and_bounded(scopes):
    _, _, first, _ = scopes
    with client() as browser:
        entered = bootstrap(browser, first[1])
        assert entered.status_code == 201
        with db() as conn:
            conn.execute("UPDATE arani.session SET idle_until=now()+interval '5 minutes' WHERE workspace_id=%s", (first[0],))
            before = conn.execute("SELECT idle_until,absolute_until FROM arani.session WHERE workspace_id=%s",
                                  (first[0],)).fetchone()
        assert browser.get(BASE, headers=BROWSER).status_code == 200
        with db() as conn:
            later = conn.execute("SELECT idle_until,absolute_until FROM arani.session WHERE workspace_id=%s",
                                 (first[0],)).fetchone()
        assert before[0] < later[0] <= later[1] == before[1]


@pytest.mark.parametrize("role_kind", ["student", "evaluator"])
def test_controller_or_actor_disablement(scopes, role_kind):
    operator, _, first, _ = scopes
    with client() as browser:
        view = bootstrap(browser, first[1]).json()
        assert switch(browser, role(view, "Fictional student"), view["csrf_token"]).status_code == 200
        operator.disable(first[0], role_kind)
        assert browser.get(BASE, headers=BROWSER).status_code == 401


def test_revocation_precedes_waiting_read_and_switch(scopes):
    operator, _, first, second = scopes
    with client() as left, client() as right:
        view = bootstrap(left, first[1]).json()
        student = role(view, "Fictional student")
        owner = role(view, "Fictional problem owner")
        changed = switch(left, student, view["csrf_token"])
        assert changed.status_code == 200
        cookie = cookie_header(left)
        csrf = changed.json()["csrf_token"]
        assert bootstrap(right, second[1]).status_code == 201

        def pending(started, mutation):
            with client() as waiting:
                started.set()
                if mutation:
                    return switch(waiting, owner, csrf, headers=cookie).status_code
                return waiting.get(BASE, headers=BROWSER | cookie).status_code

        with ThreadPoolExecutor(max_workers=2) as pool:
            with db() as locked:
                locked.execute("SELECT id FROM arani.workspace WHERE id=%s FOR UPDATE", (first[0],))
                locked.execute("""UPDATE arani.assignment SET revoked_at=clock_timestamp()
                                  WHERE workspace_id=%s AND target_actor_id=%s""", (first[0], student))
                signals = [Event(), Event()]
                tasks = [pool.submit(pending, signal, i == 1) for i, signal in enumerate(signals)]
                assert all(signal.wait(1) for signal in signals)
                assert not wait(tasks, timeout=0.04).done
            assert [task.result() for task in tasks] == [401, 401]
        before = audit_count(first[0], "assignment_revocation")
        operator.revoke(first[0], "owner")
        assert audit_count(first[0], "assignment_revocation") == before + 1
        assert right.get(BASE, headers=BROWSER).status_code == 200


def test_reset_and_retention_are_scoped(scopes):
    operator, manifest, first, second = scopes
    with client() as left, client() as right:
        assert bootstrap(left, first[1]).status_code == 201
        assert bootstrap(right, second[1]).status_code == 201
        with db() as conn:
            conn.execute("UPDATE arani.audit_event SET occurred_at=now()-interval '7 days' WHERE workspace_id=%s", (first[0],))
        operator.maintain(first[0])
        assert audit_count(first[0], "entry") == 0 and audit_count(second[0], "entry") == 1
        replacement, handoff = operator.reset(first[0], manifest)
        try:
            assert replacement not in {first[0], second[0]}
            assert left.get(BASE, headers=BROWSER).status_code == 401
            assert bootstrap(left, first[1]).status_code == 401
            assert bootstrap(left, handoff).status_code == 201
            assert right.get(BASE, headers=BROWSER).status_code == 200
        finally:
            operator.retire(replacement)


def test_foreign_key_and_role_constraints(scopes):
    _, _, first, second = scopes
    with db() as conn:
        assert conn.info.server_version == 180007
        one_actor = conn.execute("SELECT id FROM arani.actor WHERE workspace_id=%s AND kind='evaluator'",
                                 (first[0],)).fetchone()[0]
        foreign = conn.execute("SELECT id FROM arani.actor WHERE workspace_id=%s AND kind='student'",
                               (second[0],)).fetchone()[0]
        for statement, values, code in (
            ("INSERT INTO arani.actor (workspace_id,id,kind,label) VALUES (%s,%s,'student','probe')",
             (uuid4(), uuid4()), psycopg.errors.ForeignKeyViolation),
            ("""INSERT INTO arani.session (workspace_id,id,controller_id,actor_id,token_digest,csrf_digest,idle_until,absolute_until)
              VALUES (%s,%s,%s,%s,%s,%s,now()+interval '1 min',now()+interval '2 min')""",
             (first[0], uuid4(), one_actor, foreign, b"a"*32, b"b"*32), psycopg.errors.ForeignKeyViolation),
            ("""INSERT INTO arani.assignment (workspace_id,id,actor_id,issued_by,kind,target_actor_id)
              VALUES (%s,%s,%s,%s,'assume',%s)""",
             (first[0], uuid4(), one_actor, one_actor, foreign), psycopg.errors.ForeignKeyViolation),
            ("""INSERT INTO arani.assignment (workspace_id,id,actor_id,issued_by,kind,brief_id)
              VALUES (%s,%s,%s,%s,'brief_edit',%s)""",
             (first[0], uuid4(), one_actor, one_actor, uuid4()), psycopg.errors.CheckViolation),
        ):
            with pytest.raises(code), conn.transaction():
                conn.execute(statement, values)
    with db("runtime") as conn:
        for statement in ("CREATE TABLE arani.forbidden (id int)", "CREATE ROLE arani_forbidden",
                          "SELECT * FROM arani.audit_event", "DELETE FROM arani.assignment",
                          "UPDATE arani.actor SET disabled_at=now()"):
            with pytest.raises(psycopg.errors.InsufficientPrivilege), conn.transaction():
                conn.execute(statement)


def test_contended_switch_fails_without_cookie_or_committed_effect(scopes):
    _, _, first, _ = scopes
    with client() as browser:
        view = bootstrap(browser, first[1]).json()
        original = cookie_header(browser)
        with db() as locked:
            locked.execute("SELECT id FROM arani.workspace WHERE id=%s FOR UPDATE", (first[0],))
            response = switch(browser, role(view, "Fictional student"), view["csrf_token"])
            assert response.status_code == 503 and "set-cookie" not in response.headers
            assert response.json()["code"] == "temporarily_unavailable"
        assert cookie_header(browser) == original and audit_count(first[0], "switch") == 0
        current = browser.get(BASE, headers=BROWSER)
        assert current.status_code == 200 and current.json()["actor_kind"] == "evaluator"


def test_expired_assignment_loses_context_without_operator_mutation(scopes):
    _, _, first, _ = scopes
    with client() as browser:
        view = bootstrap(browser, first[1]).json()
        student = role(view, "Fictional student")
        assert switch(browser, student, view["csrf_token"]).status_code == 200
        with db() as conn:
            conn.execute("""UPDATE arani.assignment SET created_at=now()-interval '1 minute', expires_at=now()
                            WHERE workspace_id=%s AND target_actor_id=%s""", (first[0], student))
        assert browser.get(BASE, headers=BROWSER).status_code == 401


def test_failed_reseed_leaves_retired_scope_inaccessible(scopes):
    operator, manifest, first, second = scopes
    with client() as left, client() as right:
        assert bootstrap(left, first[1]).status_code == 201
        assert bootstrap(right, second[1]).status_code == 201
        broken = manifest | {"assume_targets": ["unknown"]}
        with pytest.raises(KeyError):
            operator.reset(first[0], broken)
        assert left.get(BASE, headers=BROWSER).status_code == 401
        assert right.get(BASE, headers=BROWSER).status_code == 200


def test_only_keyed_values_are_persisted(scopes):
    operator, _, first, _ = scopes
    with db() as conn:
        stored = conn.execute("SELECT bootstrap_digest FROM arani.workspace WHERE id=%s", (first[0],)).fetchone()[0]
        assert stored == operator.keys.entry_digest(first[1])
    with client() as browser:
        entered = bootstrap(browser, first[1])
        assert entered.status_code == 201
        csrf = entered.json()["csrf_token"]
        cookie = browser.cookies.get(COOKIE)
        with db() as conn:
            assert conn.execute("SELECT bootstrap_digest FROM arani.workspace WHERE id=%s",
                                (first[0],)).fetchone() == (None,)
            sid, token, protected_csrf = conn.execute(
                "SELECT id,token_digest,csrf_digest FROM arani.session WHERE workspace_id=%s", (first[0],)
            ).fetchone()
        assert token == operator.keys.session_digest(cookie)
        assert protected_csrf == operator.keys.csrf_digest(csrf)
        assert csrf == operator.keys.csrf_value(sid, cookie)
