# Staff security checklist

Read `docs/partner-principles.md` and `docs/compliance-levels.md` — research threats, controls, and compliance guidance (§4).

## Design review (after architecture)

- [ ] Trust boundaries and data flows identified
- [ ] AuthN/AuthZ model explicit
- [ ] Secrets not in code/logs; env pattern documented
- [ ] High/Critical paths flagged for human approval before implement

## Pre-release gate

- [ ] QA handoff present
- [ ] Risk classification matches changed areas
- [ ] PR / evidence includes validation commands
- [ ] Dependency/CVE scan considered for touched lockfiles
- [ ] Compliance level claim honest (not overstated)

## Verdict

- **pass** — proceed to docs/release
- **pass-with-notes** — non-blocking improvements documented
- **block** — return to implementer with prioritized fixes

Reference: `docs/operating-excellence.md`
