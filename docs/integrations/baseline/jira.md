# Jira (baseline)

**When active:** epics, stories, sprints (common in enterprise).

## pm-planner

- Epic key in handoff **Context:** `Tracking: PROJ-123`
- Map dev-flow stages to Jira status in tooling-context if team defines columns.

## Id format

`PROJECT-123` (site-specific prefix in tooling table)

## CLI / MCP

- Atlassian MCP / REST: read issue, post comment with handoff summary — no credential in repo.
- If no API: human updates Jira; agent documents intended transition in handoff.

## Confluence link

Often paired — link Confluence spec URL in same handoff block.
