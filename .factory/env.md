Status: pass: nothing to build yet

There is no package manifest (`package.json`, `pyproject.toml`,
`requirements.txt`, `setup.py`) and no application code, so there is nothing
to install, build, or test yet. The commands below were actually run against
this tree to confirm that, not assumed.

## Commands run to confirm this

```
$ ls package.json pyproject.toml requirements.txt setup.py
ls: cannot access 'package.json': No such file or directory
ls: cannot access 'pyproject.toml': No such file or directory
ls: cannot access 'requirements.txt': No such file or directory
ls: cannot access 'setup.py': No such file or directory
```

With no manifest, every install/build/test command this host supports fails
on that same missing file: `npm install` exit 254, `npm test` exit 254,
`pip install -r requirements.txt` exit 1. `pytest` exits 127 (not installed
on this host) — a fact about the host, not this repo, so it's not evidence
either way.

```
$ git ls-files
.factory/env.md
.factory/scan.md
CLAUDE.md
README.md
```

## Toolchains available

```
$ node --version && npm --version
v24.21.0
11.21.0
```

```
$ python3 --version && pip3 --version
Python 3.13.15
pip 26.2.1 from /usr/local/lib/python3.13/site-packages/pip (python 3.13)
```

Node, npm, Python, and pip are all available in this environment for whenever
the repo grows a manifest.

## Network reachability

```
$ curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 https://registry.npmjs.org/
200
$ curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 https://pypi.org/
200
$ curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 https://github.com/
000
$ curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 https://crates.io/
000
```

npm and PyPI answered with `200`; GitHub and crates.io timed out (`000`).
Only the npm and PyPI registries are reachable from here, so any future
dependency choice should come from one of those.
