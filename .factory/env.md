Status: pass: `.factory/test.sh` runs the test suite

# Install

No manifest exists (no `package.json`, `pyproject.toml`, `requirements.txt`, or
equivalent). The site is plain HTML/CSS and the test uses only the Python 3 standard
library, so there is nothing to install.

```
$ ls
CLAUDE.md  README.md  index.html  styles.css  tests
```

# Build

No build step exists. The site is static HTML/CSS served as-is.

# Test

```
$ .factory/test.sh
```

Runs `tests/test_site.py`, which parses `index.html` and asserts it has a non-empty
`<h1>`, a two-sentence `<p class="bio">`, and a `<ul class="links">` with at least one
link. Exits non-zero on failure.

# Preview

```
$ HOST=127.0.0.1 PORT=8000 .factory/preview.sh
```

Serves only `index.html` and `styles.css` (copied into a temp directory first), never
the rest of the repo.

Only the npm and PyPI registries are reachable from this environment; noted here
in case a future dependency install needs to target one of them.
