#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/../.."
[[ $(node --version) == v24.22.3 && $(npm --version) == 11.19.1 ]]
[[ $(python3 --version) == 'Python 3.12.14' ]]
mkdir -m 700 .venv
python3 -m venv .venv
npm --prefix frontend ci --ignore-scripts --no-audit --no-fund --registry=https://registry.npmjs.org
PIP_CONFIG_FILE=/dev/null .venv/bin/python -m pip --isolated install --disable-pip-version-check \
    --only-binary=:all: --require-hashes -r backend/requirements.lock
.venv/bin/python -m pip check
npm --prefix frontend ls --all
