#!/usr/bin/env bash
set -euo pipefail

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8000}"

root_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
serve_dir="$(mktemp -d)"
trap 'rm -rf "$serve_dir"' EXIT

cp "$root_dir/index.html" "$root_dir/styles.css" "$serve_dir/"

cd "$serve_dir"
exec python3 -m http.server "$PORT" --bind "$HOST"
