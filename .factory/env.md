Status: pass: nothing to build yet

# Environment

No `package.json`, `requirements.txt`, `Makefile`, Dockerfile, or any other build/test config is tracked, so there is nothing to install, nothing to build, and no test suite to run.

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
