#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/../.."
python3 - <<'PY'
import socket
with socket.socket() as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("127.0.0.1", 8443))
PY
exec .venv/bin/python -m backend.arani.serve
