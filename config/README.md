# Local foundation setup

Run from the repository root on Linux amd64 with Python 3.12.14,
Node 24.22.3, npm 11.19.1, OpenSSL and the local Docker daemon. Use a
checkout without an existing project virtual environment, private
configuration directory or reserved PostgreSQL container/volume name.

| Setting | Local example |
| --- | --- |
| Browser and API origin | `https://127.0.0.1:8443` |
| Database address | `127.0.0.1:55432` |
| Disposable database | `arani_foundation` |
| Migration and application roles | `arani_migrator`, `arani_runtime` |
| Private material | Generated in ignored `.arani-local/`, directory mode 0700 and file mode 0600 |

```sh
bash scripts/local/install.sh
python3 scripts/local/private.py
bash scripts/local/db.sh pull
bash scripts/local/db.sh start
bash scripts/local/build.sh
.venv/bin/python -m alembic -c backend/alembic.ini upgrade head
.venv/bin/python -m alembic -c backend/alembic.ini current
bash scripts/local/serve.sh
```

The database setup initializes an isolated cluster and creates only a
disposable database, two scoped roles and the migration metadata schema.
Alembic owns its version table through the migrator. The runtime role can
read the revision and has no migration or database administration rights.
The five domain boundaries are described in the
[backend ownership map](../backend/arani/README.md).

From another terminal, run the live and private readiness checks:

```sh
curl --fail --cacert .arani-local/localhost.pem https://127.0.0.1:8443/api/v1/health/live
.venv/bin/python -m scripts.local.probe
```

Run the automated foundation checks while both services are running:

```sh
.venv/bin/python -m pytest -q tests/unit tests/integration
```

The probe supplies the operator key from its private file in memory.
The evaluation origin has no operator key. Keep browser and system trust
settings untouched. The certificate is scoped to explicit local trust and
expires after two days. Keep the HTTPS listener on loopback. A fresh
private configuration requires a fresh unused local directory.

Stop the application with Ctrl+C. With the owned database still running,
run:

```sh
bash scripts/local/db.sh drop-smoke
bash scripts/local/db.sh stop
```

Teardown drops the disposable database and roles, then stops and removes
only the labeled task container. It retains the dedicated PostgreSQL
volume. A later startup intentionally refuses an existing volume name.
Any decision to reuse or remove the retained volume requires separate
approval. No external preview is configured.
