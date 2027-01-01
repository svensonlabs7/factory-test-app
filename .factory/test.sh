#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

echo "Install: no dependency manifest, nothing to install."
echo "Build: static HTML/CSS, nothing to build."

echo "Test: tests/test_site.py"
python3 tests/test_site.py
