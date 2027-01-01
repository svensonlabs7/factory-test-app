Status: pass: .factory/test.sh

# Install

No manifest exists (no `package.json`, `pyproject.toml`, `requirements.txt`, or
equivalent). The site is plain HTML/CSS and the test/preview tooling uses only the
Python standard library. There is nothing to install.

```
$ ls
CLAUDE.md  README.md  site  test
```

# Build

No build step exists. `site/index.html` and `site/styles.css` are served as-is.

# Test

```
$ .factory/test.sh
PASS: exactly one h1 with non-empty text (found 1)
PASS: bio has exactly two sentences (found 2)
PASS: link list has at least 2 links (found 3)
```

`.factory/test.sh` is `set -euo pipefail` and exits non-zero if the test fails; there
is nothing to install or build first, so it's a one-line wrapper around
`python3 test/test_page.py`.

# Preview

```
$ HOST=127.0.0.1 PORT=8000 .factory/preview.sh
```

Serves only `site/` over HTTP on `$HOST:$PORT` (defaults `127.0.0.1:8000`) via
`python3 -m http.server --directory site`. No secrets or network calls, and nothing
outside `site/` (repo root, `.git/`, `.claude/`, any untracked `.env`) is reachable
regardless of which `$HOST` it's bound to.

Only the npm and PyPI registries are reachable from this environment; noted here
in case a future dependency install needs to target one of them.
