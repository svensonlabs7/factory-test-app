Status: pass: python3 test/test_page.py

# Install

No manifest exists (no `package.json`, `pyproject.toml`, `requirements.txt`, or
equivalent). The site is plain HTML/CSS and the test/preview tooling uses only the
Python standard library. There is nothing to install.

```
$ ls
CLAUDE.md  README.md  index.html  styles.css  test
```

# Build

No build step exists. `index.html` and `styles.css` are served as-is.

# Test

```
$ python3 test/test_page.py
PASS: heading is present
PASS: bio has exactly two sentences (found 2)
PASS: link list has at least 2 links (found 3)
```

# Preview

```
$ HOST=127.0.0.1 PORT=8000 .factory/preview.sh
```

Serves the repo root over HTTP on `$HOST:$PORT` (defaults `127.0.0.1:8000`) via
`python3 -m http.server`. No secrets or network calls.

Only the npm and PyPI registries are reachable from this environment; noted here
in case a future dependency install needs to target one of them.
