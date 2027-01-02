"""Add the scoped fictional evaluator identity, session and audit tables."""

from alembic import op

revision = "060a02000001"
down_revision = "060a01000001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE arani.workspace (
            id uuid PRIMARY KEY, created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
            fixture_revision text NOT NULL,
            classification text NOT NULL DEFAULT 'synthetic' CHECK (classification = 'synthetic'),
            state text NOT NULL DEFAULT 'active' CHECK (state IN ('active','retired')),
            bootstrap_digest bytea UNIQUE CHECK (octet_length(bootstrap_digest) = 32),
            bootstrap_expires_at timestamptz, retired_at timestamptz,
            CHECK ((bootstrap_digest IS NULL) = (bootstrap_expires_at IS NULL)),
            CHECK (bootstrap_expires_at > created_at),
            CHECK ((state = 'retired') = (retired_at IS NOT NULL)),
            CHECK (state = 'active' OR bootstrap_digest IS NULL)
        )
    """)
    op.execute("""
        CREATE TABLE arani.actor (
            workspace_id uuid NOT NULL REFERENCES arani.workspace(id), id uuid NOT NULL,
            created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
            kind text NOT NULL CHECK (kind IN ('evaluator','student','owner','academic','curator')),
            label text NOT NULL CHECK (length(btrim(label)) BETWEEN 1 AND 160), disabled_at timestamptz,
            PRIMARY KEY (workspace_id,id), UNIQUE (workspace_id,label)
        )
    """)
    op.execute("""
        CREATE TABLE arani.session (
            workspace_id uuid NOT NULL REFERENCES arani.workspace(id), id uuid NOT NULL,
            created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
            controller_id uuid NOT NULL, actor_id uuid NOT NULL,
            token_digest bytea NOT NULL UNIQUE CHECK (octet_length(token_digest) = 32),
            csrf_digest bytea NOT NULL CHECK (octet_length(csrf_digest) = 32),
            idle_until timestamptz NOT NULL, absolute_until timestamptz NOT NULL, revoked_at timestamptz,
            PRIMARY KEY (workspace_id,id),
            FOREIGN KEY (workspace_id,controller_id) REFERENCES arani.actor(workspace_id,id),
            FOREIGN KEY (workspace_id,actor_id) REFERENCES arani.actor(workspace_id,id),
            CHECK (created_at <= idle_until AND idle_until <= absolute_until)
        )
    """)
    op.execute("CREATE INDEX session_controller ON arani.session(workspace_id,controller_id)")
    op.execute("CREATE INDEX session_actor ON arani.session(workspace_id,actor_id)")
    op.execute("""
        CREATE TABLE arani.assignment (
            workspace_id uuid NOT NULL REFERENCES arani.workspace(id), id uuid NOT NULL,
            created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
            actor_id uuid NOT NULL, issued_by uuid NOT NULL,
            kind text NOT NULL, target_actor_id uuid,
            brief_id uuid, concept_id uuid, source_id uuid, contribution_id uuid,
            expires_at timestamptz, revoked_at timestamptz,
            PRIMARY KEY (workspace_id,id),
            FOREIGN KEY (workspace_id,actor_id) REFERENCES arani.actor(workspace_id,id),
            FOREIGN KEY (workspace_id,issued_by) REFERENCES arani.actor(workspace_id,id),
            FOREIGN KEY (workspace_id,target_actor_id) REFERENCES arani.actor(workspace_id,id),
            CONSTRAINT assignment_identity_kinds CHECK (
                (kind = 'assume' AND target_actor_id IS NOT NULL AND actor_id <> target_actor_id)
                OR (kind = 'curator_setup' AND target_actor_id IS NULL)
            ),
            CONSTRAINT assignment_business_targets_deferred CHECK (
                brief_id IS NULL AND concept_id IS NULL AND source_id IS NULL AND contribution_id IS NULL
            ),
            CHECK (expires_at IS NULL OR expires_at > created_at)
        )
    """)
    op.execute("""
        CREATE UNIQUE INDEX assignment_live_target ON arani.assignment(workspace_id,actor_id,kind,target_actor_id)
        WHERE revoked_at IS NULL AND target_actor_id IS NOT NULL
    """)
    op.execute("""
        CREATE UNIQUE INDEX assignment_live_targetless ON arani.assignment(workspace_id,actor_id,kind)
        WHERE revoked_at IS NULL AND target_actor_id IS NULL
    """)
    op.execute("CREATE INDEX assignment_target ON arani.assignment(workspace_id,target_actor_id)")
    op.execute("""
        CREATE TABLE arani.audit_event (
            workspace_id uuid NOT NULL REFERENCES arani.workspace(id), id uuid NOT NULL,
            created_at timestamptz NOT NULL DEFAULT transaction_timestamp(),
            actor_id uuid, event_kind text NOT NULL CHECK (event_kind IN (
                'fixture_setup','entry','switch','logout','assignment_revocation','actor_disabled','workspace_retired'
            )),
            outcome text NOT NULL CHECK (outcome = 'accepted'),
            correlation_id uuid NOT NULL, subject_kind text CHECK (subject_kind IN ('actor','assignment')),
            subject_id uuid, occurred_at timestamptz NOT NULL,
            PRIMARY KEY (workspace_id,id),
            FOREIGN KEY (workspace_id,actor_id) REFERENCES arani.actor(workspace_id,id),
            CHECK ((subject_kind IS NULL) = (subject_id IS NULL))
        )
    """)
    op.execute("CREATE INDEX audit_workspace_time ON arani.audit_event(workspace_id,occurred_at)")
    op.execute("CREATE INDEX audit_correlation ON arani.audit_event(correlation_id)")
    op.execute("GRANT USAGE ON SCHEMA arani TO arani_runtime")
    op.execute("""
        GRANT SELECT (id,created_at,classification,state,bootstrap_digest,bootstrap_expires_at),
        UPDATE (bootstrap_digest,bootstrap_expires_at) ON arani.workspace TO arani_runtime
    """)
    op.execute("GRANT SELECT (workspace_id,id,kind,label,disabled_at) ON arani.actor TO arani_runtime")
    op.execute("""
        GRANT SELECT (workspace_id,actor_id,kind,target_actor_id,expires_at,revoked_at)
        ON arani.assignment TO arani_runtime
    """)
    op.execute("""
        GRANT SELECT (workspace_id,id,controller_id,actor_id,token_digest,csrf_digest,idle_until,absolute_until,revoked_at),
        INSERT (workspace_id,id,controller_id,actor_id,token_digest,csrf_digest,created_at,idle_until,absolute_until),
        UPDATE (idle_until,revoked_at) ON arani.session TO arani_runtime
    """)
    op.execute("""
        GRANT INSERT (workspace_id,id,actor_id,event_kind,outcome,correlation_id,subject_kind,subject_id,occurred_at)
        ON arani.audit_event TO arani_runtime
    """)


def downgrade() -> None:
    for table in ("audit_event", "assignment", "session", "actor", "workspace"):
        op.execute(f"DROP TABLE arani.{table}")
    op.execute("REVOKE USAGE ON SCHEMA arani FROM arani_runtime")
