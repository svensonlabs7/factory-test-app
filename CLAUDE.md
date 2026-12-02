Scanned 2026-12-02, e70fc13: safe, model check: safe. Full record: `.factory/scan.md`.

## What this is

A throwaway app the factory builds against while it learns to work on other
repos (see `README.md`). There is no application code yet: no package
manifest, no framework, just the host's Node and Python toolchains.

## Build and test

Nothing to install, build, or run yet. See `.factory/env.md` for the commands
tried, their exit codes, and the available toolchains.

## Conventions

None established beyond matching `README.md`'s plain, short style — there is
no application code yet to set any other pattern.

## Domain terms

None yet; there is no domain model.

## Do not touch

There is no application code to protect yet. `.factory/` and `CLAUDE.md`
itself are the factory's own onboarding notes, not app behavior.

## Map

One subsystem: **docs** — the repo's own description of its purpose
(`README.md`) plus the factory's onboarding notes (this file, `.factory/env.md`,
and `.factory/scan.md`). No request paths and no data stores exist because
there is no application code.
