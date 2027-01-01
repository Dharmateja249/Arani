"""Integration checks against the disposable PostgreSQL database and roles."""

import psycopg
from psycopg.errors import InsufficientPrivilege
import pytest

from backend.arani.database import REVISION
from backend.arani.settings import PRIVATE, private_secret


def connection(role="runtime", database="arani_foundation", *, use_wrong_password=False):
    secret = private_secret(PRIVATE / f"{'migration' if role == 'migrator' else 'runtime'}.secret")
    return psycopg.connect(
        host="127.0.0.1", port=55432, dbname=database, user=f"arani_{role}",
        password="invalid-test-value" if use_wrong_password else secret.get_secret_value(),
        connect_timeout=2,
    )


def test_server_version_and_migration_state():
    with connection() as conn:
        assert conn.info.server_version == 180007
        assert conn.execute("SELECT current_database(), current_user").fetchone() == (
            "arani_foundation", "arani_runtime"
        )
        assert conn.execute("SELECT version_num FROM arani_meta.alembic_version").fetchall() == [(REVISION,)]


def test_runtime_database_isolation_and_password_enforcement():
    with pytest.raises(psycopg.OperationalError, match="password authentication failed"):
        connection(use_wrong_password=True)
    with pytest.raises(psycopg.OperationalError, match="permission denied for database"):
        connection(database="postgres")


def test_migration_ownership_and_rights():
    with connection("migrator") as conn:
        assert conn.execute(
            "SELECT tableowner FROM pg_tables WHERE schemaname = 'arani_meta' AND tablename = 'alembic_version'"
        ).fetchone() == ("arani_migrator",)
        with conn.transaction(force_rollback=True):
            conn.execute("CREATE TABLE arani_meta.imp01_probe (id integer)")
        assert conn.execute("SELECT to_regclass('arani_meta.imp01_probe')").fetchone() == (None,)


def test_runtime_cannot_migrate_or_administer():
    with connection() as conn:
        assert conn.execute(
            "SELECT rolsuper, rolcreatedb, rolcreaterole, rolreplication, rolbypassrls "
            "FROM pg_roles WHERE rolname = current_user"
        ).fetchone() == (False, False, False, False, False)
        assert conn.execute(
            "SELECT has_schema_privilege('arani_meta', 'CREATE'), "
            "has_schema_privilege('public', 'CREATE'), "
            "has_table_privilege('arani_meta.alembic_version', 'UPDATE'), "
            "pg_has_role('arani_migrator', 'MEMBER')"
        ).fetchone() == (False, False, False, False)
        with pytest.raises(InsufficientPrivilege), conn.transaction():
            conn.execute("CREATE TABLE arani_meta.imp01_probe (id integer)")
