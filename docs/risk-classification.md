# Risk Classification

Every change gets exactly one risk level before implementation. When in doubt between two levels, choose the higher.

## Levels

| Level | Definition | Required before merge |
| --- | --- | --- |
| **Low** | Isolated change; existing tests cover it; no behavior change visible to users or other modules | Lint + typecheck + unit tests green |
| **Medium** | Touches business logic, public functions, or user-visible behavior; blast radius understood | Low requirements + integration tests + written plan in PR |
| **High** | Touches authentication, authorization, billing/payments, database schema or migrations, permissions, external API contracts, or infrastructure | Medium requirements + full test suite + human design review + rollback plan |
| **Critical** | Touches production data, secrets handling, security boundaries, or anything irreversible | High requirements + explicit human approval before any edit + tested rollback |

## Decision rules

Apply in order; first match wins:

| If the change touches… | Then risk is at least… |
| --- | --- |
| Secrets, credentials, encryption, production data deletion | Critical |
| Auth flows, permission checks, billing, DB migrations, infra-as-code | High |
| Business logic, shared utilities, public API surface, data models | Medium |
| One module, covered by tests, no exported behavior change | Low |

Additional escalators (each bumps risk one level, max Critical):

- No existing test coverage for the touched code
- Change spans more than 10 files
- Behavior change cannot be feature-flagged or easily reverted
- The agent could not fully trace who consumes the changed code

## Agent behavior per level

| Level | Plan required | Human approval before edit | Rollback plan |
| --- | --- | --- | --- |
| Low | No (state risk in output) | No | No |
| Medium | Yes, in the same response | No | Recommended |
| High | Yes, before editing | Yes | Required |
| Critical | Yes, before editing | Yes, explicit | Required and tested |
