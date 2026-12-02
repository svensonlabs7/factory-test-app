Status: pass: node --test test.mjs

# Install

No manifest exists (no `package.json`, `pyproject.toml`, `requirements.txt`, or
equivalent), and none is needed. The page is static HTML/CSS and the test uses
only Node's built-in `node:test`/`node:assert` modules.

```
$ ls
CLAUDE.md  README.md  index.html  styles.css  test.mjs
```

# Build

No build step exists. `index.html` and `styles.css` are served as-is.

# Test

```
$ node --test test.mjs
✔ page has a heading
✔ page has a two-sentence bio
✔ page has a short list of links
✔ page links its stylesheet
```

Only the npm and PyPI registries are reachable from this environment; noted here
in case a future dependency install needs to target one of them.
