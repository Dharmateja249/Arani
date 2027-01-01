#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/../../frontend"
./node_modules/.bin/tsc --project tsconfig.json --noEmit
./node_modules/.bin/vite build
