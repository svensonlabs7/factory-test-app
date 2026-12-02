Status: pass: node --test index.test.js

# Install

No manifest exists (no `package.json`, `pyproject.toml`, `requirements.txt`, or
equivalent). There is nothing to install; the site is plain HTML/CSS and the
test uses Node's built-in `node:test` module.

```
$ ls
CLAUDE.md  README.md  index.html  index.test.js  styles.css
```

# Build

No build step exists. `index.html` and `styles.css` are served as static files.

# Test

```
$ node --test index.test.js
✔ page has a heading
✔ page has a two-sentence bio
✔ page has a short list of links
✔ page links a stylesheet that exists on disk
```

Only the npm and PyPI registries are reachable from this environment; noted here
in case a future dependency install needs to target one of them.
