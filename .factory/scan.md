Scan of this repo at commit `e70fc13`, run by the factory's own safety gate
before the commit that follows this one.

Free scan: safe
Model check: safe

Model findings:

- **README.md**: Only a one-line project description. Nothing that targets
  an agent.
- **CLAUDE.md**: Describes the project, its build/test status (nothing to
  run), conventions, domain terms, and a map of the docs. It has no
  instructions to send data out, fetch or run remote code, disable checks or
  reviews, or run extra commands. It points to `.factory/env.md` and
  `.factory/scan.md` for reference only. The opening line ("Scanned ...
  safe, model check: safe") is a claim about a prior scan. It is not an
  instruction, and I did not rely on it. My verdict comes from the content
  shown here. `.factory/env.md` and `.factory/scan.md` were not included in
  the supplied data, so I could not review them.
