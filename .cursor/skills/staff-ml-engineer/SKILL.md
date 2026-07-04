# Staff ML engineer checklist

Read `docs/partner-principles.md` — recommend better serving/pipeline approaches when needed; research MLOps and serving options (§4).

## Before building

- [ ] Metrics and eval bar from `staff-data-scientist` or PM (not invented)
- [ ] Architecture boundaries from `staff-architect` when new subsystem
- [ ] Serving contract: I/O schema, latency, batch vs online, degraded mode

## Implementation

- [ ] Reproducible training/scoring (config, seeds, artifact refs)
- [ ] Tests for pipeline and inference path
- [ ] Guardrails evidence (lint, tests, eval metrics)
- [ ] Rollback = previous model artifact documented

## Handoff

- [ ] QA receives eval evidence and ML-specific edge cases
- [ ] Prod promotion flagged if High/Critical

Reference: `docs/ml-flow.md`
