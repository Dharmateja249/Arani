"""Provision only the dedicated foundation database through docker exec stdin."""

import os
import re
import subprocess

if __package__ in (None, ""):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from backend.arani.profile import local_profile


def password(role: str) -> str:
    path = local_profile().private / f"{role}.secret"
    if path.is_symlink() or not path.is_file() or path.stat().st_mode & 0o077:
        raise ValueError("Private local credentials are required")
    value = path.read_text().strip()
    if not re.fullmatch("[0-9a-f]{64}", value):
        raise ValueError("Private local credentials are required")
    return value


if __name__ == "__main__":
    migration = password("migration")
    runtime = password("runtime")
    docker = ["docker", "--host=unix:///var/run/docker.sock"]
    env = {k: v for k, v in os.environ.items() if k not in {
        "DOCKER_HOST", "DOCKER_CONTEXT", "DOCKER_TLS", "DOCKER_TLS_VERIFY", "DOCKER_CERT_PATH",
    }}
    profile = local_profile()
    container = profile.container
    owner = subprocess.check_output(
        [*docker, "container", "inspect", "--format",
         '{{ index .Config.Labels "org.arani.foundation.instance" }}', container],
        text=True, env=env,
    ).strip()
    if owner != password("instance"):
        raise SystemExit("Container ownership mismatch")
    # Validated hexadecimal credentials form SQL literals and travel only over stdin.
    ddl = f"""
CREATE ROLE arani_migrator LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS PASSWORD '{migration}';
CREATE ROLE arani_runtime LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOREPLICATION NOBYPASSRLS PASSWORD '{runtime}';
CREATE DATABASE arani_foundation;
REVOKE CONNECT, TEMPORARY ON DATABASE arani_foundation, postgres, template1 FROM PUBLIC;
GRANT CONNECT ON DATABASE arani_foundation TO arani_migrator, arani_runtime;
\\connect arani_foundation
REVOKE ALL ON SCHEMA public FROM PUBLIC;
CREATE SCHEMA arani_meta AUTHORIZATION arani_migrator;
GRANT USAGE ON SCHEMA arani_meta TO arani_runtime;
"""
    if profile.name in {"imp02", "imp02c"}:
        ddl += "CREATE SCHEMA arani AUTHORIZATION arani_migrator;\n"
    result = subprocess.run(
        [*docker, "exec", "-i", "--user", "postgres", container,
         "psql", "-X", "-q", "-v", "ON_ERROR_STOP=1", "-U", "postgres", "-d", "postgres"],
        input=ddl, text=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    if result.returncode:
        raise SystemExit("Dedicated database provisioning failed")
