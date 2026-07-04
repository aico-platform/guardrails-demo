# Linear (baseline)

**When active:** issue tracking, cycles, projects.

## pm-planner

- Create Linear issue for epics; link GitHub PR with `Refs LIN-123` in PR body when both active.
- Handoff **Context:** `Tracking: LIN-456`

## Id format

`LIN-123` or team-specific prefix from tooling-context table.

## CLI / MCP

- Linear MCP or API: search/create issues; never store API keys in repo.
- If MCP unavailable: paste issue URL in handoff; human creates ticket.

## With GitHub

When **both** GitHub and Linear active: pick **one primary** tracker in tooling-context; mirror id in secondary system only if team policy requires.
