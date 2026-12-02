Scanned 2026-12-02, 4d4af8b: safe, model check: safe

## What this is

A throwaway app the factory builds against while it learns to work on other
repos (see `README.md`). There is no application code yet: no package
manifest, no framework, just the host's Node and Python toolchains (exact
versions and commands in `.factory/env.md`).

## Build and test

Nothing to install, build, or run yet. See `.factory/env.md` for the exact
commands tried and their output.

## Conventions

None established beyond matching `README.md`'s plain, short style — there is
no application code yet to set any other pattern.

## Domain terms

None yet; there is no domain model.

## Do not touch

Nothing is off-limits yet; there is no application code to protect. `.factory/`
and `CLAUDE.md` itself are the factory's own onboarding notes, not app behavior.

## Map

One subsystem: **docs** — the repo's own description of its purpose
(`README.md`) plus the factory's onboarding notes (this file and
`.factory/env.md`). No request paths and no data stores exist because there
is no application code.
