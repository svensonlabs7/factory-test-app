Scanned 2026-12-01, 4d4af8b: safe (free scan), safe (model check)

## What this is

`factory-test-app` is a throwaway repo the factory uses to practice working on other people's repos. No application code, stack, runtime, or dependencies are tracked; everything here is documentation.

## Build and test

Nothing to install, build, or run (see "What this is"). `.factory/env.md` lists the toolchain available in this environment for when code lands.

## Conventions

No source exists yet to match a style, test pattern, or folder layout against. Follow whatever the next feature's own playbook calls for.

## Domain terms

None yet.

## Do not touch

`.gitignore` excludes `.claude/` (the factory's own tooling, copied in untracked) and `floorplan/` (a generated map); don't force-add either past it.

## Map

One subsystem, `docs`: `README.md`, `CLAUDE.md`, and `.factory/env.md`. No request paths, services, or data stores exist, since there is no code.
