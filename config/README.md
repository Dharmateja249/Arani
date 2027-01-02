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
.venv/bin/python -m alembic -c backend/alembic.ini upgrade 060a01000001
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


## IMP-02 fictional evaluator profile

The allowlisted name `imp02` uses `.arani-local-imp02/`,
`arani-imp02-postgres` and `arani-imp02-postgres-data`. It shares the
foundation's two loopback ports, so the two profiles cannot run in
parallel. Start with the reviewed locked environment, cached image, and
unused IMP-02 resource names. Keep the IMP-01 volume unmounted.

```sh
export ARANI_PROFILE=imp02
python3 -m scripts.local.private
bash scripts/local/db.sh verify-image
bash scripts/local/db.sh start
.venv/bin/python -m alembic -c backend/alembic.ini upgrade head
.venv/bin/python -m scripts.local.identity seed FX-A
.venv/bin/python -m scripts.local.identity seed FX-B
bash scripts/local/build.sh
bash scripts/local/serve.sh
```

The operator hands the contents of the corresponding owner-only
`FX-A.entry.secret` or `FX-B.entry.secret` file to the authorized evaluator
through a private channel. Use the configured HTTPS origin
`https://127.0.0.1:8443/entry` with scoped trust for the local certificate.
The browser accepts only that exact configured origin. The operator
credential and migration credentials never enter the browser.

`scripts.local.identity` accepts only the two named slots.
`revoke FX-A student` revokes that assume grant. `disable FX-A academic`
disables the named fictional actor. `reset FX-A` commits retirement before
allocating a replacement with fresh identities. `maintain FX-A` clears
expired entry/session state, retires expired workspaces and trims the
slot's eligible audit history. It also checks prior workspaces retired by
the local reset command. Invoke maintenance explicitly. No archive is
created. The published [candidate policy](../docs/design-stage-review.md#candidate-fixture-and-retention-policy)
supplies the approved timing bounds.

```sh
.venv/bin/python -m scripts.local.probe
.venv/bin/python -m pytest -q tests/unit tests/integration
.venv/bin/python -m scripts.local.identity retire FX-A
.venv/bin/python -m scripts.local.identity retire FX-B
```

After stopping the application, run `bash scripts/local/db.sh drop-smoke`
and `bash scripts/local/db.sh stop` under the same explicit profile.
This removes the proof database and its scoped login roles and retains the
owned volume. The startup command refuses retained volumes. Before any
later approved reuse, verify the exact volume and its ownership label
against the private instance file, confirm the image digest and both ports,
and obtain approval for an explicit scoped reuse command. Use the same
profile and name, keep the IMP-01 volume unmounted, and provision a new
empty proof database with fresh credentials and the reviewed migration.
Review a new-profile alternative if credentials or ownership cannot be
established. Volume deletion requires separate approval.

The new migration adds only the identity tables and minimized audit
storage. Deferred assignment target columns remain null until their
owning migrations can add same-workspace foreign keys and enable the
corresponding kinds. Full backup/restore, business authorization and
browser verification are separate gates.

## IMP-02C proof profile

Use the same setup, fixture and teardown commands with
`ARANI_PROFILE=imp02c` for a separately approved fresh proof run.
This profile uses `.arani-local-imp02c/`, `arani-imp02c-postgres`,
and `arani-imp02c-postgres-data`. The earlier profiles and volumes are
independent. The startup command refuses an existing volume.

Browser verification requires a sandboxed browser with a private data
directory and a genuinely isolated trust store containing only the
two-day Arani server leaf. On Linux, a Chromium user-data directory
alone may still use a shared NSS database. Use a separate owner-only
home and NSS database, keep certificate validation active, and confirm
both the negative untrusted navigation and the trusted navigation to
`https://127.0.0.1:8443/entry`. Compare the served leaf's SHA-256
fingerprint and verify the IP SAN. Keep the TLS private key out of the
browser environment. See the [IMP-02C environment observations](../codex-evidence/evidence-index.md#imp-02c).

## Manual hosted browser proof

The [identity browser workflow](../.github/workflows/identity-browser-proof.yml)
is a review candidate for one manual run after publication on default branch
`main`. It accepts the reviewed full commit SHA and checks it before
runtime setup. Confirm Actions access, no-cost public standard runner compute,
and adoption of the two pinned runtime setup actions before dispatch. Leave
`upload_evidence` off unless available no-cost artifact storage has been
confirmed. The proposed artifact limit is 1 MiB with one-day retention.

The job uses Ubuntu 24.04 x64, glibc 2.39, Python 3.12.14, Node 24.22.3 and
npm 11.19.1. It reuses the existing application lock files and installs the
[separate browser lock](../tests/e2e/requirements.lock) in the proof virtual
environment. Playwright 1.62.0 selects full Chromium 151.0.7922.34, revision
1234. The runner must fetch the pinned browser archive from the official
Playwright CDN. Its availability from GitHub Actions remains unverified.
No OS package installation is included.

The runner needs `certutil` from `libnss3-tools` for isolated NSS trust,
OpenSSL and curl for TLS/HTTPS, Docker for the pinned PostgreSQL image,
and `ss` and `ldd` from `iproute2` and `libc-bin` for local checks.
Playwright's Ubuntu 24.04 Chromium library list is `libasound2t64`,
`libatk-bridge2.0-0t64`, `libatk1.0-0t64`, `libatspi2.0-0t64`,
`libcairo2`, `libcups2t64`, `libdbus-1-3`, `libdrm2`, `libgbm1`,
`libglib2.0-0t64`, `libnspr4`, `libnss3`, `libpango-1.0-0`,
`libx11-6`, `libxcb1`, `libxcomposite1`, `libxdamage1`,
`libxext6`, `libxfixes3`, `libxkbcommon0`, and `libxrandr2`.
If actual runner probes identify a missing tool or library, stop and
request approval for the specific missing package and its purpose.

The job uses fresh loopback-only `imp02c` services. The browser gate
checks normal sandbox diagnostics and the exact served leaf, then tests
untrusted rejection and trusted navigation in distinct browser processes.
The test-only delay holds a genuine old API response across an actual
role switch. The expiry test changes the disposable session timestamp
under the workspace lock. Browser interactions are separate from the
32-case server regression suite.

Cleanup uses the existing owned container and scoped fixture commands.
Temporary browser homes are removed and remaining runner-local storage
expires with the job. Raw logs, profiles, traces, network captures and
private files remain outside upload scope. Use the sanitized job summary
when uploads are off or evidence exceeds the size limit. If sandbox or
TLS capability fails on the runner, keep the progression gate open and
use a separately approved isolated Linux VM.
