#!/usr/bin/env bash
# Serves only site/, never the repo root, so no untracked file next to it
# (secrets, .git, .claude) is ever reachable regardless of $HOST.
set -euo pipefail

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8000}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

exec python3 -m http.server "$PORT" --bind "$HOST" --directory "$REPO_ROOT/site"
