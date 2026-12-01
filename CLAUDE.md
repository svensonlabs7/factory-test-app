Scanned 2026-12-01, 4d4af8b: safe (free scan), safe (model check)

## What this is

`factory-test-app` is a throwaway repo the factory uses to practice working on other people's repos. Right now it's a blank slate: one `README.md` and nothing else, no stack, no runtime, no dependencies.

## Build and test

Nothing to install, build, or run yet. See `.factory/env.md` for the commands checked and their output. When code lands, add real commands here and in `.factory/env.md`.

## Conventions

None established yet. `README.md` is the only file, so there is no existing style, test pattern, or folder layout to match. Follow whatever the next feature's own playbook calls for.

## Domain terms

None yet.

## Do not touch

Nothing is off-limits inside this repo; it's a disposable test app. `.claude/` is the factory's own tooling, copied in untracked and not part of this repo, so don't move or commit it. `floorplan/` is a generated map that ignores itself; don't commit it either.

## Map

One subsystem: `docs`, which is just `README.md`, a one-line note explaining the repo's purpose. There are no request paths, no services, and no data stores, since there is no code.

## Fork being rebuilt

There is no prior site implementation in this repo. Everything built for its eventual purpose will be net-new; nothing needs to be kept or replaced.
