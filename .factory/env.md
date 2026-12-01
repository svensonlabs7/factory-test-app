Status: pass: nothing to build yet

# Environment

Before this onboarding commit, this repo was `git ls-files` → one file, `README.md`. There is no `package.json`, `requirements.txt`, `Makefile`, Dockerfile, or any other build/test config, so there was nothing for a package manager to install, nothing to build, and no test suite to run.

## What I checked

Output below is from before this commit added `.factory/env.md` and `CLAUDE.md`; re-running these commands on this commit or later will also list those two files.

```
$ git ls-files
README.md
$ find . -maxdepth 2 -not -path './.git*' -not -path './.claude*' -not -path './floorplan*'
.
./README.md
```

No manifest file of any kind was present, confirming there was no install/build/test step yet.

## Toolchain available in this environment, for when the site gets built

```
$ node --version
v24.21.0
$ npm --version
11.21.0
$ python3 --version
Python 3.13.15
```

Only the npm and PyPI registries are reachable from here, so any future install step should use one of those two.
