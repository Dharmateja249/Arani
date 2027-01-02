"""Read Committed, workspace-first transactions for evaluator identity."""

from dataclasses import dataclass, field
from functools import partial
import hmac
from time import monotonic
from uuid import UUID, uuid4

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from .policy import (
    ABSOLUTE, IDLE, TOUCH_INTERVAL, WORKSPACE, Keys, active_grant, live_session, live_workspace,
    new_credential, valid_credential,
)


class Rejected(Exception):
    def __init__(self, status: int, code: str):
        self.status = status
        self.code = code


def unauthorized():
    return Rejected(401, "session_required")


def concealed():
    return Rejected(404, "resource_not_found")


def unavailable():
    return Rejected(503, "temporarily_unavailable")


def run(connection, query, **parameters):
    return connection.execute(text(query), parameters)


def audit(query, workspace, kind, correlation, now, *, actor=None, subject_kind=None, subject=None):
    query("""
        INSERT INTO arani.audit_event
        (workspace_id,id,actor_id,event_kind,outcome,correlation_id,subject_kind,subject_id,occurred_at)
        VALUES (:workspace,:id,:actor,:kind,'accepted',:correlation,:subject_kind,:subject,:now)
    """, workspace=workspace, id=uuid4(), actor=actor, kind=kind, correlation=correlation,
        subject_kind=subject_kind, subject=subject, now=now)


def workspace_guard(query, workspace, *, sharing=False):
    guard = "SHARE" if sharing else "UPDATE"
    return query(f"""
        SELECT id,created_at,state,classification,bootstrap_digest,bootstrap_expires_at
        FROM arani.workspace WHERE id=:workspace FOR {guard}
    """, workspace=workspace).one_or_none()


def server_time(query):
    return query("SELECT clock_timestamp()").scalar_one()


@dataclass(frozen=True)
class SessionResult:
    view: dict
    cookie: str = field(repr=False)


class Identity:
    def __init__(self, engine, keys: Keys):
        self.engine = engine
        self.keys = keys

    def _transaction(self, action, deadline, *, allow_retry=True):
        for attempt in range(2):
            retry = False
            commit_started = False
            try:
                with self.engine.connect() as conn, conn.begin():
                    def sql(query, **params):
                        remaining = int((deadline - monotonic()) * 1000)
                        if remaining < 10:
                            raise unavailable()
                        statement = min(remaining, 150)
                        lock = min(remaining, 150 if attempt == 0 else 75)
                        run(conn, "SELECT set_config('statement_timeout', :stmt, true), "
                                  "set_config('lock_timeout', :lock, true)",
                            stmt=f"{statement}ms", lock=f"{lock}ms")
                        return run(conn, query, **params)

                    result = action(sql)
                    if monotonic() >= deadline:
                        raise unavailable()
                    commit_started = True
                return result
            except SQLAlchemyError as exc:
                state = getattr(getattr(exc, "orig", None), "sqlstate", None)
                # The transaction context has rolled back before this handler.
                retry = allow_retry and not commit_started and attempt == 0 and state in {"40001", "40P01"}
            if not retry or deadline - monotonic() < 0.1:
                raise unavailable() from None
        raise unavailable()

    def _actors(self, sql, workspace):
        return {
            row.id: row for row in sql("""
                SELECT id,kind,label,disabled_at FROM arani.actor WHERE workspace_id=:workspace
            """, workspace=workspace) if row.disabled_at is None
        }

    def _targets(self, sql, workspace, controller, actors, now):
        grants = sql("""
            SELECT target_actor_id,expires_at,revoked_at FROM arani.assignment
            WHERE workspace_id=:workspace AND actor_id=:controller AND kind='assume'
            ORDER BY target_actor_id
        """, workspace=workspace, controller=controller)
        return {
            grant.target_actor_id: actors[grant.target_actor_id] for grant in grants
            if grant.target_actor_id in actors and active_grant(grant, now)
        }

    def _view(self, actor, targets, expiry, csrf):
        return {
            "actor_id": str(actor.id), "actor_label": actor.label, "actor_kind": actor.kind,
            "synthetic": True,
            "permitted_switch_targets": [
                {"actor_id": str(target.id), "label": target.label}
                for target in sorted(targets.values(), key=lambda target: target.label)
            ],
            "expires_at": expiry.isoformat(), "csrf_token": csrf,
        }

    def _issue(self, sql, workspace, controller, actor, targets, absolute, now):
        sid, cookie = uuid4(), new_credential()
        csrf = self.keys.csrf_value(sid, cookie)
        expiry = min(now + IDLE, absolute)
        sql("""
            INSERT INTO arani.session
            (workspace_id,id,controller_id,actor_id,token_digest,csrf_digest,created_at,idle_until,absolute_until)
            VALUES (:workspace,:id,:controller,:actor,:token,:csrf,:now,:idle,:absolute)
        """, workspace=workspace, id=sid, controller=controller, actor=actor.id,
            token=self.keys.session_digest(cookie), csrf=self.keys.csrf_digest(csrf),
            now=now, idle=expiry, absolute=absolute)
        return SessionResult(self._view(actor, targets, expiry, csrf), cookie)

    def bootstrap(self, value, correlation, deadline):
        if not valid_credential(value):
            raise unauthorized()
        digest = self.keys.entry_digest(value)

        def operation(sql):
            workspace = sql("SELECT id FROM arani.workspace WHERE bootstrap_digest=:digest",
                            digest=digest).scalar_one_or_none()
            if workspace is None:
                raise unauthorized()
            row = workspace_guard(sql, workspace)
            now = server_time(sql)
            if not live_workspace(row, now) or row.bootstrap_digest is None or not hmac.compare_digest(
                row.bootstrap_digest, digest
            ) or row.bootstrap_expires_at <= now:
                raise unauthorized()
            actors = self._actors(sql, workspace)
            evaluators = [actor for actor in actors.values() if actor.kind == "evaluator"]
            if len(evaluators) != 1:
                raise unauthorized()
            evaluator = evaluators[0]
            targets = self._targets(sql, workspace, evaluator.id, actors, now)
            sql("UPDATE arani.workspace SET bootstrap_digest=NULL,bootstrap_expires_at=NULL WHERE id=:workspace",
                workspace=workspace)
            result = self._issue(sql, workspace, evaluator.id, evaluator, targets,
                                 min(now + ABSOLUTE, row.created_at + WORKSPACE), now)
            audit(sql, workspace, "entry", correlation, now, actor=evaluator.id)
            return result

        return self._transaction(operation, deadline)

    def _resolve(self, sql, cookie, *, sharing=False):
        if not valid_credential(cookie):
            raise unauthorized()
        digest = self.keys.session_digest(cookie)
        workspace = sql("SELECT workspace_id FROM arani.session WHERE token_digest=:digest",
                        digest=digest).scalar_one_or_none()
        if workspace is None:
            raise unauthorized()
        workspace_row = workspace_guard(sql, workspace, sharing=sharing)
        now = server_time(sql)
        if not live_workspace(workspace_row, now):
            raise unauthorized()
        row = sql("""
            SELECT id,workspace_id,controller_id,actor_id,token_digest,csrf_digest,idle_until,absolute_until,revoked_at
            FROM arani.session WHERE workspace_id=:workspace AND token_digest=:digest
        """, workspace=workspace, digest=digest).one_or_none()
        if not live_session(row, now) or not hmac.compare_digest(row.token_digest, digest):
            raise unauthorized()
        actors = self._actors(sql, workspace)
        controller = actors.get(row.controller_id)
        actor = actors.get(row.actor_id)
        if controller is None or controller.kind != "evaluator" or actor is None:
            raise unauthorized()
        targets = self._targets(sql, workspace, controller.id, actors, now)
        if actor.id != controller.id and actor.id not in targets:
            raise unauthorized()
        return row, actor, targets, now

    def current(self, cookie, deadline):
        def read(sql, *, sharing):
            row, actor, targets, now = self._resolve(sql, cookie, sharing=sharing)
            csrf = self.keys.csrf_value(row.id, cookie)
            if not self.keys.correct_csrf(row.csrf_digest, csrf):
                raise unauthorized()
            expiry = min(now + IDLE, row.absolute_until)
            due = expiry - row.idle_until >= TOUCH_INTERVAL
            if due and not sharing:
                sql("UPDATE arani.session SET idle_until=:expiry WHERE workspace_id=:workspace AND id=:id",
                    expiry=expiry, workspace=row.workspace_id, id=row.id)
            return self._view(actor, targets, expiry if due and not sharing else row.idle_until, csrf), due

        view, due = self._transaction(partial(read, sharing=True), deadline)
        if due:
            view, _ = self._transaction(partial(read, sharing=False), deadline, allow_retry=False)
        return view

    def change(self, cookie, csrf, correlation, deadline, *, target=None):
        def operation(sql):
            row, actor, targets, now = self._resolve(sql, cookie)
            if not self.keys.correct_csrf(row.csrf_digest, csrf):
                raise Rejected(403, "csrf_rejected")
            if target is not None and target not in targets:
                raise concealed()
            sql("UPDATE arani.session SET revoked_at=:now WHERE workspace_id=:workspace AND id=:id",
                now=now, workspace=row.workspace_id, id=row.id)
            if target is None:
                audit(sql, row.workspace_id, "logout", correlation, now, actor=actor.id)
                return None
            result = self._issue(sql, row.workspace_id, row.controller_id, targets[target], targets,
                                 row.absolute_until, now)
            audit(sql, row.workspace_id, "switch", correlation, now, actor=row.controller_id,
                  subject_kind="actor", subject=target)
            return result

        return self._transaction(operation, deadline)
