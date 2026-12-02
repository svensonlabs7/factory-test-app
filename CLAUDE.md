Scanned 2026-12-02, ab139fc: safe, model check: safe.

## What this is

A throwaway app the factory builds against while it learns to work on other
repos (see `README.md`). There is no application code yet: no package
manifest, no framework, just the host's Node and Python toolchains.

## Build and test

Nothing to install, build, or run yet. See `.factory/env.md` for the commands
tried, their exit codes, and the available toolchains.

## Conventions

None established beyond matching `README.md`'s plain, short style.

## Domain terms

None yet.

## Do not touch

`.factory/` and `CLAUDE.md` itself are the factory's own onboarding notes,
not app behavior.

## Map

One subsystem: **docs** — the repo's own description of its purpose
(`README.md`) plus the factory's onboarding notes (this file and
`.factory/env.md`). No request paths and no data stores exist.
