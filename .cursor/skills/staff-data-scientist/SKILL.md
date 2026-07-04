# Staff data scientist checklist

Read `docs/partner-principles.md` — challenge wrong metrics, leakage, and weak experimental design; research methods and tooling (§4).

## Problem framing

- [ ] Success metric defined and measurable
- [ ] Baseline identified (random, heuristic, or current production)
- [ ] Constraints documented (latency, fairness, privacy, regulatory)
- [ ] Data sources located and sampled (Verified where possible)

## Experiment / analysis

- [ ] EDA covers quality, missingness, label integrity
- [ ] Train/validation/test split strategy explicit — no leakage
- [ ] Offline eval protocol reproducible (commands + outputs)
- [ ] **Recommendation** if user's metric or approach is flawed

## Handoff

- [ ] `staff-ml-engineer` or `staff-architect` can proceed without re-deriving metrics
- [ ] Risks (bias, drift, PII) in handoff

Reference: `docs/ml-flow.md`
