Scanned 2026-12-02, 4d4af8b: safe, model check: safe

## What this is

A throwaway app the factory builds against while it learns to work on other
repos (see `README.md`). Today it is just that README: no application code,
no package manifest, no framework, no stack beyond whatever the host machine
provides (Node v24, Python 3.13 — see `.factory/env.md`).

## Build and test

Nothing to install, build, or run yet. See `.factory/env.md` for the exact
commands tried and their output.

## Conventions

None established — `README.md` is the only tracked file and sets no pattern
beyond its own two lines. Match its plain, short style if you add to it.

## Domain terms

None yet; there is no domain model.

## Do not touch

Nothing is off-limits yet; there is no code to protect. `.factory/` and
`CLAUDE.md` itself are the factory's own onboarding notes, not app behavior.

## Map

One subsystem: **docs** — `README.md`, stating the repo's throwaway purpose.
No request paths and no data stores exist because there is no application.

## Fork status

This repo isn't a fork of an existing app being rebuilt; it is an
intentionally empty scaffold. Nothing here needs to be kept or replaced —
any future feature (e.g. a personal-site page) is a net-new build on top of
the current single-file state, not a migration.
