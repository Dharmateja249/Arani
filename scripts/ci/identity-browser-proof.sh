#!/usr/bin/env bash
set -euo pipefail
umask 077
ulimit -c 0
cd -- "$(dirname -- "$0")/../.."
[[ "${GITHUB_ACTIONS:-}" == true && "${GITHUB_EVENT_NAME:-}" == workflow_dispatch ]]
[[ "${GITHUB_REPOSITORY:-}" == Dharmateja249/Arani && "${GITHUB_REF:-}" == refs/heads/main ]]
[[ "${ARANI_PROFILE:-}" == imp02c && -n "${RUNNER_TEMP:-}" ]]
proof="${ARANI_PROOF_ROOT:?}"
[[ "$proof" == "$RUNNER_TEMP/arani-browser-proof" && ! -L "$proof" ]]
evidence="$proof/evidence"
summary="$evidence/summary.txt"

record() { printf '%s\n' "$*" >> "$summary"; }

phase() {
    local name=$1 status=0
    shift
    "$@" >"$proof/$name.log" 2>&1 || status=$?
    record "$name exit=$status"
    if (( status != 0 )); then
        printf 'Proof phase %s failed with exit %s. Raw logs excluded.\n' "$name" "$status" >&2
        return "$status"
    fi
}

owned() {
    [[ -O "$proof" && -f "$proof/owner" && ! -L "$proof/owner" ]]
    [[ $(<"$proof/owner") == "$GITHUB_RUN_ID/$GITHUB_RUN_ATTEMPT/$GITHUB_SHA" ]]
}

setup_npm() {
    local digest='ztsxKxt/kkIaAs+2i0GU6I+DRmUdrNasxTZKJe9TCdSjKxlhah/4r/hl5ygMD6XAg1qZ9c2TNomR4qgOydp10g=='
    curl --fail --silent --show-error --proto '=https' --max-time 45 \
        https://registry.npmjs.org/npm/-/npm-11.19.1.tgz -o "$proof/npm.tgz" || return
    [[ $(openssl dgst -sha512 -binary "$proof/npm.tgz" | openssl base64 -A) == "$digest" ]] || return 1
    mkdir "$proof/npm" "$proof/bin" || return
    tar -xzf "$proof/npm.tgz" --strip-components=1 -C "$proof/npm" || return
    ln -s "$proof/npm/bin/npm-cli.js" "$proof/bin/npm"
}

install_browser() {
    local python=.venv/bin/python
    PIP_CONFIG_FILE=/dev/null "$python" -m pip --isolated install --disable-pip-version-check \
        --only-binary=:all: --require-hashes --index-url https://pypi.org/simple \
        -r tests/e2e/requirements.lock || return
    "$python" -m pip check || return
    "$python" tests/e2e/browser_proof.py manifest || return
    "$python" -m playwright install --no-shell chromium || return
    local browser
    browser=$("$python" tests/e2e/browser_proof.py executable) || return
    ldd "$browser" >"$proof/browser-libraries.txt" || return
    if grep -F 'not found' "$proof/browser-libraries.txt" >"$proof/missing-libraries.txt"; then
        while read -r soname _; do
            [[ "$soname" =~ ^[[:alnum:]_.+-]+$ ]] && record "missing browser library: $soname"
        done <"$proof/missing-libraries.txt"
        return 1
    fi
    [[ -x "$browser" ]]
}

wait_https() {
    local i
    for i in {1..35}; do
        curl --fail --silent --cacert .arani-local-imp02c/localhost.pem --max-time 2 \
            https://127.0.0.1:8443/api/v1/health/live >/dev/null && return 0
        sleep 1
    done
    return 1
}

run() {
    mkdir -m 700 "$proof"
    printf '%s\n' "$GITHUB_RUN_ID/$GITHUB_RUN_ATTEMPT/$GITHUB_SHA" >"$proof/owner"
    mkdir -m 700 "$evidence"
    record "commit=$GITHUB_SHA"
    # Use only the Linux x64 artifacts reviewed for this workflow.
    source /etc/os-release
    [[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(uname -m)" == x86_64 && "$EUID" != 0 ]]
    [[ $(getconf GNU_LIBC_VERSION) == 'glibc 2.39' ]]
    [[ $(node --version) == v24.22.3 && $(python3 --version) == 'Python 3.12.14' ]]
    record 'runtime=Ubuntu 24.04 x64 glibc 2.39 Python 3.12.14 Node 24.22.3 npm 11.19.1'
    for tool in certutil openssl curl docker ss ldd; do
        command -v "$tool" >/dev/null || { record "missing runner tool: $tool"; return 1; }
    done
    phase npm setup_npm
    export PATH="$proof/bin:$PATH"
    export PLAYWRIGHT_BROWSERS_PATH="$proof/browsers"
    export PLAYWRIGHT_DOWNLOAD_CONNECTION_TIMEOUT=45000
    export NPM_CONFIG_CACHE="$proof/npm-cache"
    export PIP_CACHE_DIR="$proof/pip-cache"
    [[ $(npm --version) == 11.19.1 ]]
    phase application-locks bash scripts/local/install.sh
    phase browser-lock install_browser
    phase shell-syntax bash -c 'for file in scripts/local/*.sh scripts/ci/*.sh; do bash -n "$file" || exit; done'
    phase build bash scripts/local/build.sh
    phase private-profile python3 -m scripts.local.private
    touch "$proof/private-profile-owned"
    phase image bash scripts/local/db.sh pull
    phase database bash scripts/local/db.sh start
    phase upgrade .venv/bin/python -m alembic -c backend/alembic.ini upgrade head
    phase migration-heads .venv/bin/python -m alembic -c backend/alembic.ini heads
    phase migration-current .venv/bin/python -m alembic -c backend/alembic.ini current
    [[ $(<"$proof/migration-heads.log") == '060a02000001 (head)' ]]
    [[ $(<"$proof/migration-current.log") == '060a02000001 (head)' ]]
    phase seed-FX-A .venv/bin/python -m scripts.local.identity seed FX-A
    phase seed-FX-B .venv/bin/python -m scripts.local.identity seed FX-B
    bash scripts/local/serve.sh >"$proof/serve.log" 2>&1 &
    printf '%s\n' "$!" >"$proof/app.pid"
    phase https wait_https
    phase readiness .venv/bin/python -m scripts.local.probe
    phase baseline .venv/bin/python -m pytest -q --tb=no --junitxml="$proof/baseline.xml" tests/unit tests/integration
    .venv/bin/python - "$proof/baseline.xml" <<'PYTEST_REPORT'
from collections import Counter
import sys
from xml.etree import ElementTree

cases = ElementTree.parse(sys.argv[1]).findall(".//testcase")
assert all(not list(case) or all(node.tag == "properties" for node in case) for case in cases)
counts = Counter(
    "unit" if case.attrib["classname"].startswith("tests.unit.")
    else "identity" if case.attrib["classname"].endswith(".test_identity")
    else "foundation"
    for case in cases
)
assert counts == {"unit": 7, "identity": 17, "foundation": 8}, counts
PYTEST_REPORT
    record 'baseline: 32 distinct tests passed (7 unit, 8 foundation integration, 17 identity integration)'
    phase browser .venv/bin/python tests/e2e/browser_proof.py run
}

cleanup() {
    if [[ ! -e "$proof" ]]; then
        printf 'Proof resources were never created. The browser gate remains open.\n' >> "$GITHUB_STEP_SUMMARY"
        return
    fi
    owned
    local status=0 pid='' slot
    if [[ -f "$proof/app.pid" ]]; then
        read -r pid < "$proof/app.pid"
        if [[ "$pid" =~ ^[1-9][0-9]*$ && -d "/proc/$pid" ]]; then
            if [[ "$(ps -p "$pid" -o args=)" == '.venv/bin/python -m backend.arani.serve' ]] &&
               [[ "$(readlink "/proc/$pid/cwd")" == "$PWD" ]]; then
                kill -TERM "$pid" || status=1
                for _ in {1..15}; do
                    kill -0 "$pid" 2>/dev/null || break
                    sleep 0.2
                done
                if kill -0 "$pid" 2>/dev/null; then status=1; fi
            else
                status=1
            fi
        fi
    fi
    if [[ -f "$proof/private-profile-owned" ]]; then
        local container='arani-imp02c-postgres' instance label
        if docker --host=unix:///var/run/docker.sock container inspect "$container" >/dev/null 2>&1; then
            read -r instance < .arani-local-imp02c/instance.secret
            label=$(docker --host=unix:///var/run/docker.sock container inspect \
                --format '{{ index .Config.Labels "org.arani.foundation.instance" }}' "$container")
            if [[ -n "$instance" && "$label" == "$instance" ]]; then
                for slot in FX-A FX-B; do
                    if [[ -f ".arani-local-imp02c/$slot.workspace" ]]; then
                        .venv/bin/python -m scripts.local.identity retire "$slot" \
                            >"$proof/retire-$slot.log" 2>&1 || status=1
                    fi
                done
                bash scripts/local/db.sh drop-smoke >"$proof/drop.log" 2>&1 || status=1
                bash scripts/local/db.sh stop >"$proof/stop.log" 2>&1 || status=1
            else
                status=1
            fi
        fi
    fi
    if [[ -n $(ss -H -ltn '( sport = :55432 or sport = :8443 )') ]]; then status=1; fi
    if [[ -d "$proof/browser-homes" ]]; then
        rm -rf -- "$proof/browser-homes" || status=1
    fi
    record "cleanup exit=$status; runner-local volume and remaining workspace are disposable"
    {
        printf '### Arani identity browser proof\n\n```text\n'
        cat "$summary"
        printf '```\n'
    } >> "$GITHUB_STEP_SUMMARY"
    return "$status"
}

check_evidence() {
    [[ -e "$proof" ]] || return 0
    owned
    python3 - "$evidence" <<'PY'
import os
from pathlib import Path
import sys

folder = Path(sys.argv[1])
allowed = {"summary.txt", "signed-out.png", "invalid-entry.png", "fictional-workspace.png", "narrow.png"}
files = list(folder.iterdir())
if (files and all(p.name in allowed and p.is_file() and not p.is_symlink() for p in files)
        and sum(p.stat().st_size for p in files) <= 1_048_576):
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        output.write("ready=true\n")
PY
}

case "${1:-}" in
    run) run ;;
    cleanup) cleanup ;;
    evidence) check_evidence ;;
    *) exit 2 ;;
esac
