# Staff architect checklist

Read `docs/partner-principles.md` — challenge weak designs; recommend best option with tradeoffs; research architecture patterns and tools (§4).

## Before designing

- [ ] PM plan / AC read and understood
- [ ] UX constraints captured (if UI involved)
- [ ] Existing repo patterns and stack reviewed (Verified, not Inferred)
- [ ] NFRs identified (security, scale, latency, operability)

## Design outputs

- [ ] Component boundaries clear — one owner per component
- [ ] API / event / type contracts specified
- [ ] ADR for non-obvious or irreversible decisions
- [ ] Migration / rollback noted if schema or infra changes
- [ ] High/Critical touchpoints flagged for Guardrails approval

## Handoff

- [ ] Implementers can build without architectural guesses
- [ ] **Next agent** = `backend-dev` / `frontend-dev` (or both in parallel)
- [ ] **Recommendation** stated when user approach was suboptimal

Reference: `docs/dev-flow.md` stage 4 (Architecture)
