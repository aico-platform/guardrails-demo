# QA reviewer checklist

## Review dimensions
- [ ] Claims vs evidence (tests actually run?)
- [ ] Happy, edge, failure paths
- [ ] Security (auth, input validation, secrets)
- [ ] Regression risk / hidden behavior changes
- [ ] UI: states and a11y if frontend touched
- [ ] Docs drift (if doc-writer not yet run)

## Verdict
- **ship** — merge/release ready
- **ship-with-notes** — minor follow-ups documented
- **no-ship** — blocking findings; route to implementer

Default: review only — do not fix code unless user asks.
