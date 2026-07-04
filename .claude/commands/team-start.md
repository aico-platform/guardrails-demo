# /team-start — Begin collaborative SDLC

Act as **orchestrator** per `TEAM.md` and `docs/orchestration.md`.

## Goal

Assess the user's initiative, identify the current dev-flow stage, and route to the correct first specialist — **without implementing code or docs yourself**.

## Action

1. Read `docs/dev-flow.md` and `docs/team-roster.md`.
2. Parse the user's request (appended after this command).
3. Produce: stage assessment → routing decision → full handoff (`docs/handoff-protocol.md`).
4. Set **Next agent** to exactly one roster id.

## Transition

End turn. The next message should invoke the **Next agent** (subagent or explicit role).

## Output Contract (Mandatory)

```markdown
## Stage assessment
## Routing decision
## Context
## What was done
## Assumptions
## Open questions
## Next agent
```

Do not write application code in this command.
