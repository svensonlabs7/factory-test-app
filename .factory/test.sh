#!/usr/bin/env bash
# No dependency manifest and no build step exist in this repo (see CLAUDE.md);
# the only step is running the test suite.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

python3 test/test_page.py
