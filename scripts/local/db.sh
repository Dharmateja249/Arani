#!/usr/bin/env bash
set -euo pipefail

root=$(cd -- "$(dirname -- "$0")/../.." && pwd)
case ${ARANI_PROFILE:-imp01} in
    imp01) profile=imp01; private="$root/.arani-local" ;;
    imp02c) profile=imp02c; private="$root/.arani-local-imp02c" ;;
    imp02) profile=imp02; private="$root/.arani-local-imp02" ;;
    *) echo "Unknown Arani local profile." >&2; exit 2 ;;
esac
export ARANI_PROFILE="$profile"
image='docker.io/library/postgres@sha256:07315615d76e42127d2030b527f049d8a0af49e64f2b6fe6fcde26f9ce4bf786'
config_id='sha256:d476eb14946f8bdb46d61e914fdba97ba0d471db07f0d96b111235dff4b1489c'
container="arani-$profile-postgres"
volume="$container-data"
label='org.arani.foundation.instance'

docker_local() {
    env -u DOCKER_HOST -u DOCKER_CONTEXT -u DOCKER_TLS -u DOCKER_TLS_VERIFY -u DOCKER_CERT_PATH \
        docker --host=unix:///var/run/docker.sock "$@"
}

owned_container() {
    local owner
    owner=$(docker_local container inspect --format '{{ index .Config.Labels "org.arani.foundation.instance" }}' "$container")
    [[ "$owner" == "$instance" ]] || { echo "Container ownership mismatch." >&2; return 1; }
}

verify_image() {
    local identity
    identity=$(docker_local image inspect --format '{{.Id}} {{.Os}} {{.Architecture}}' "$image")
    [[ "$identity" == "$config_id linux amd64" ]] || { echo "Image identity mismatch." >&2; return 1; }
    printf '%s\n' "$identity"
}

if [[ ${1:-} == pull ]]; then
    docker_local pull --platform linux/amd64 "$image"
    verify_image
    exit
fi
if [[ ${1:-} == verify-image ]]; then
    verify_image
    exit
fi

[[ -d "$private" && ! -L "$private" && $(stat -c %a "$private") == 700 ]]
for purpose in instance bootstrap migration runtime; do
    secret_file="$private/$purpose.secret"
    [[ -f "$secret_file" && ! -L "$secret_file" && $(stat -c %a "$secret_file") == 600 ]]
done
IFS= read -r instance < "$private/instance.secret"
[[ "$instance" =~ ^[0-9a-f]{64}$ ]]
docker_local info --format '{{.ServerVersion}}' >/dev/null

case ${1:-} in
    start)
        verify_image
        if docker_local container inspect "$container" >/dev/null 2>&1 ||
           docker_local volume inspect "$volume" >/dev/null 2>&1; then
            echo "Arani container or volume name already exists. No resource was reused." >&2
            exit 1
        fi
        python3 - <<'PY'
import socket
with socket.socket() as sock:
    sock.bind(("127.0.0.1", 55432))
PY
        docker_local volume create --label "$label=$instance" "$volume" >/dev/null
        volume_owner=$(docker_local volume inspect --format '{{ index .Labels "org.arani.foundation.instance" }}' "$volume")
        [[ "$volume_owner" == "$instance" ]] || { echo "Volume ownership mismatch." >&2; exit 1; }
        docker_local run --detach --pull never --platform linux/amd64 \
            --name "$container" --label "$label=$instance" --restart no \
            --cpus 1 --memory 512m --memory-swap 512m --pids-limit 128 \
            --security-opt no-new-privileges=true \
            --publish 127.0.0.1:55432:5432 \
            --mount "type=volume,source=$volume,target=/var/lib/postgresql" \
            --mount "type=bind,source=$private/bootstrap.secret,target=/run/secrets/arani-bootstrap,readonly" \
            --env POSTGRES_PASSWORD_FILE=/run/secrets/arani-bootstrap \
            --env 'POSTGRES_INITDB_ARGS=--auth-local=peer --auth-host=scram-sha-256' \
            "$image" >/dev/null
        for attempt in {1..30}; do
            if docker_local exec --user postgres "$container" pg_isready -h 127.0.0.1 -p 5432 -U postgres >/dev/null 2>&1; then
                if ! (cd -- "$root" && python3 -m scripts.local.provision); then
                    echo "Dedicated database provisioning failed. Use owned-resource teardown." >&2
                    exit 1
                fi
                echo "Dedicated Arani PostgreSQL database and least-privilege roles initialized."
                exit
            fi
            [[ $(docker_local container inspect --format '{{.State.Running}}' "$container") == true ]] ||
                { echo "PostgreSQL container stopped before readiness." >&2; exit 1; }
            sleep 1
        done
        echo "PostgreSQL readiness timeout. Use owned-resource teardown." >&2
        exit 1
        ;;
    drop-smoke)
        owned_container
        docker_local exec -i --user postgres "$container" psql -X -q -v ON_ERROR_STOP=1 -U postgres -d postgres <<'SQL'
DROP DATABASE IF EXISTS arani_foundation;
DROP ROLE IF EXISTS arani_runtime;
DROP ROLE IF EXISTS arani_migrator;
SELECT count(*) = 0 AS disposable_database_removed FROM pg_database WHERE datname = 'arani_foundation';
SELECT count(*) = 0 AS scoped_roles_removed FROM pg_roles WHERE rolname IN ('arani_migrator', 'arani_runtime');
SQL
        ;;
    stop)
        owned_container
        docker_local stop "$container" >/dev/null
        docker_local rm "$container" >/dev/null
        printf 'Container removed. Dedicated volume retained: %s\n' "$volume"
        ;;
    *)
        echo "Usage: bash scripts/local/db.sh {pull|verify-image|start|drop-smoke|stop}" >&2
        exit 2
        ;;
esac
