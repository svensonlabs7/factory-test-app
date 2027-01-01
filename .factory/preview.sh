#!/usr/bin/env bash
# Serves the static site on $HOST:$PORT. No credentials, no external calls.
set -euo pipefail

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8000}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

exec python3 -m http.server "$PORT" --bind "$HOST" --directory "$REPO_ROOT"
