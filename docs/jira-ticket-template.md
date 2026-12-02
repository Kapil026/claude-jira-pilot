# Jira ticket template for Claude tasks

Copy this into the ticket description. Every section is required unless marked optional.
Then add the label `claude-ready` only when the Definition of Ready below is met.

```text
Task type: Bug fix | Feature by pattern | Unit tests
Repository: Kapil026/claude-jira-pilot

## Context
Files / modules involved, and the reference implementation to copy (path).

## Acceptance criteria
1. Given ..., when ..., then ... (exact status codes, exact JSON, exact names)
2. ...

## Repro steps (Bug fix only)
1. ...
Expected: ...
Actual: ...

## Out of scope
What must not change.

## Test data (optional)
Sample inputs.
```

## Definition of Ready (all must be true before adding `claude-ready`)
- Task type is one of the three above.
- One repository, one module.
- Every acceptance criterion can be checked by a test.
- No auth, secrets, CI, dependencies or infrastructure.
- A developer would estimate it at 1 story point or less.

## Labels
| Label | Set by | Meaning |
|---|---|---|
| `claude-ready` | Human | Ticket meets the Definition of Ready; Claude may pick it up |
| `claude-in-progress` | Claude | A run is working on it (status In Progress) |
| `claude-pr-ready` | Claude | Draft PR open, verification passed (status In Review) |
| `claude-blocked` | Claude | Ticket unclear; questions in a comment (status To Do) |
| `claude-failed` | Claude | Could not pass verification in 3 attempts (status To Do) |

## Status flow
To Do (`claude-ready`) → In Progress (`claude-in-progress`) → In Review (`claude-pr-ready`) → Done (human merges)
