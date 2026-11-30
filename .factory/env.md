Status: fail: no package.json, so there are no dependencies to install, nothing to build, and no test runner to invoke

Toolchain present: node v24.21.0, npm 11.21.0, python3 3.13.15, pip 26.2.1. Only the npm and PyPI registries are reachable, but neither was needed: the repo has no manifest to install against.

## Install

```
$ npm install
```
```
npm error code ENOENT
npm error syscall open
npm error path /workspace/project/package.json
npm error errno -2
npm error enoent Could not read package.json: Error: ENOENT: no such file or directory, open '/workspace/project/package.json'
npm error enoent This is related to npm not being able to find a file.
```

## Build

```
$ npm run build
```
```
npm error code ENOENT
npm error syscall open
npm error path /workspace/project/package.json
npm error errno -2
npm error enoent Could not read package.json: Error: ENOENT: no such file or directory, open '/workspace/project/package.json'
```

## Test

```
$ npm test
```
```
npm error code ENOENT
npm error syscall open
npm error path /workspace/project/package.json
npm error errno -2
npm error enoent Could not read package.json: Error: ENOENT: no such file or directory, open '/workspace/project/package.json'
```

## Why

The repo has no application code yet, just `README.md` and the factory's own
`.claude/` skill and agent scaffolding. There is no `package.json`,
lockfile, source tree, or test framework to install, build, or run.
`node`, `npm`, and `python3` are present and reachable, so once the
one-page personal site described in the onboarding request is built
(an `index.html`, a CSS file, and a test), this file's commands and
their expected-pass output should be filled in against that real
`package.json`.
