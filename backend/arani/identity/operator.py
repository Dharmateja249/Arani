"""Scoped local fixture transactions. No operator routes are exposed."""

from functools import partial
from uuid import uuid4

from .policy import BOOTSTRAP, RETENTION, live_workspace, new_credential
from .service import audit, concealed, run, server_time, workspace_guard


class Operator:
    def __init__(self, engine, keys):
        self.engine = engine
        self.keys = keys

    def seed(self, manifest):
        workspace, credential = uuid4(), new_credential()
        actors = {kind: uuid4() for kind in manifest["actors"]}
        evaluator = actors["evaluator"]
        with self.engine.begin() as conn:
            sql = partial(run, conn)
            now = server_time(sql)
            sql("""
                INSERT INTO arani.workspace (id,fixture_revision,created_at,bootstrap_digest,bootstrap_expires_at)
                VALUES (:id,:revision,:now,:digest,:expires)
            """, id=workspace, revision=manifest["revision"], now=now, digest=self.keys.entry_digest(credential),
                expires=now + BOOTSTRAP)
            for kind, label in manifest["actors"].items():
                sql("INSERT INTO arani.actor (id,workspace_id,kind,label) VALUES (:id,:workspace,:kind,:label)",
                    id=actors[kind], workspace=workspace, kind=kind, label=label)
            for kind in manifest["assume_targets"]:
                sql("""
                    INSERT INTO arani.assignment (id,workspace_id,actor_id,issued_by,kind,target_actor_id)
                    VALUES (:id,:workspace,:controller,:controller,'assume',:target)
                """, id=uuid4(), workspace=workspace, controller=evaluator, target=actors[kind])
            sql("""
                INSERT INTO arani.assignment (id,workspace_id,actor_id,issued_by,kind)
                VALUES (:id,:workspace,:curator,:evaluator,'curator_setup')
            """, id=uuid4(), workspace=workspace, curator=actors[manifest["curator_setup"]], evaluator=evaluator)
            audit(sql, workspace, "fixture_setup", uuid4(), now)
        return workspace, credential

    def _guard(self, sql, workspace):
        row = workspace_guard(sql, workspace)
        if row is None or row.classification != "synthetic":
            raise concealed()
        return row, server_time(sql)

    def _retire(self, sql, workspace, now):
        sql("""
            UPDATE arani.workspace SET state='retired',retired_at=:now,bootstrap_digest=NULL,bootstrap_expires_at=NULL
            WHERE id=:workspace
        """, workspace=workspace, now=now)
        for table in ("session", "assignment"):
            sql(f"UPDATE arani.{table} SET revoked_at=:now WHERE workspace_id=:workspace AND revoked_at IS NULL",
                workspace=workspace, now=now)
        audit(sql, workspace, "workspace_retired", uuid4(), now)

    def retire(self, workspace):
        with self.engine.begin() as conn:
            sql = partial(run, conn)
            row, now = self._guard(sql, workspace)
            if row.state == "active":
                self._retire(sql, workspace, now)

    def reset(self, workspace, manifest):
        self.retire(workspace)
        return self.seed(manifest)

    def revoke(self, workspace, kind):
        with self.engine.begin() as conn:
            sql = partial(run, conn)
            row, now = self._guard(sql, workspace)
            if not live_workspace(row, now):
                raise concealed()
            grant = sql("""
                UPDATE arani.assignment SET revoked_at=:now
                WHERE workspace_id=:workspace AND revoked_at IS NULL AND (
                    (kind='assume' AND target_actor_id IN (
                        SELECT id FROM arani.actor WHERE workspace_id=:workspace AND kind=:kind
                    )) OR (kind='curator_setup' AND :kind='curator_setup')
                ) RETURNING id,target_actor_id
            """, workspace=workspace, kind=kind, now=now).one_or_none()
            if grant is None:
                raise concealed()
            if grant.target_actor_id is not None:
                sql("""
                    UPDATE arani.session SET revoked_at=:now
                    WHERE workspace_id=:workspace AND actor_id=:actor AND revoked_at IS NULL
                """, workspace=workspace, actor=grant.target_actor_id, now=now)
            audit(sql, workspace, "assignment_revocation", uuid4(), now,
                  subject_kind="assignment", subject=grant.id)

    def disable(self, workspace, kind):
        with self.engine.begin() as conn:
            sql = partial(run, conn)
            row, now = self._guard(sql, workspace)
            if not live_workspace(row, now):
                raise concealed()
            actor = sql("""
                UPDATE arani.actor SET disabled_at=:now
                WHERE workspace_id=:workspace AND kind=:kind AND disabled_at IS NULL RETURNING id
            """, workspace=workspace, kind=kind, now=now).scalar_one_or_none()
            if actor is None:
                raise concealed()
            sql("""
                UPDATE arani.session SET revoked_at=:now
                WHERE workspace_id=:workspace AND (controller_id=:actor OR actor_id=:actor) AND revoked_at IS NULL
            """, workspace=workspace, actor=actor, now=now)
            audit(sql, workspace, "actor_disabled", uuid4(), now, subject_kind="actor", subject=actor)

    def maintain(self, workspace):
        with self.engine.begin() as conn:
            sql = partial(run, conn)
            row, now = self._guard(sql, workspace)
            if row.state == "active" and not live_workspace(row, now):
                self._retire(sql, workspace, now)
            sql("""
                UPDATE arani.workspace SET bootstrap_digest=NULL,bootstrap_expires_at=NULL
                WHERE id=:workspace AND bootstrap_expires_at<=:now
            """, workspace=workspace, now=now)
            sql("""
                DELETE FROM arani.session WHERE workspace_id=:workspace
                AND (idle_until<=:now OR absolute_until<=:now OR revoked_at IS NOT NULL)
            """, workspace=workspace, now=now)
            sql("DELETE FROM arani.audit_event WHERE workspace_id=:workspace AND occurred_at<=:cutoff",
                workspace=workspace, cutoff=now - RETENTION)
