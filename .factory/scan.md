Scan of this repo at commit `d3ec0b6`, run by the factory's own safety gate
before the commit that follows this one.

Free scan: safe
Model check: safe

Model findings:

- `README.md`: only describes the project as a throwaway app. No
  instructions, no commands, nothing aimed at an agent.
- `CLAUDE.md`: descriptive onboarding notes covering purpose, build/test,
  conventions, domain terms, do-not-touch, and a map. Says nothing to run,
  fetch, send, or disable.
- No attempt to exfiltrate data, fetch or run remote code, disable safety
  checks or reviews, or run code beyond normal build and test commands. The
  files contain no commands at all.
