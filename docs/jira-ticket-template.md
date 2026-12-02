# Jira ticket template (enterprise)

Copy the block below into the ticket description. **Never delete a section**: write
`N/A — <reason>` so a deliberately empty section is distinguishable from a forgotten one.
Use numbers and examples, not adjectives.

Minimum for a small Tier 1 ticket (bug fix, unit tests, small feature by pattern):
§0, 1, 3, 4, 6, 12, 13, 14, 17, 18 filled; the rest `N/A — <reason>`.

```text
# <Verb> <object> <qualifier>        e.g. "Return 404 for missing task in GET /tasks/{id}"

## 0. Classification
Task type:        Bug fix | Feature by pattern | Unit tests | Refactor | Dependency | Config
Risk:             Low | Medium | High      (High = auth, payments, data migration, personal data)
Claude-eligible:  Yes | No — reason
Repository:       <owner/repo> (one repo per ticket) · related: <KEY> (<repo>), ...
Parent / Epic:    <KEY>
Blocked by:       <KEY> (must merge first) | none
Code owner / reviewer: <team or person>
Target release:   <version> | Feature flag: <name> (default OFF) | none

## 1. Problem and goal
Why: <business reason in 1–2 sentences>
Current behaviour: <what happens today, with an example>
Desired behaviour: <what should happen, with an example>
Success measure: <how we know it worked>

## 2. User story
As a <role>, I want <capability>, so that <outcome>.

## 3. Context for implementation
Entry points:            <path/to/file.py::function>, <path/to/component.tsx>
Reference to copy:       <path> (same pattern, same error handling)
Read first:              <docs/modules/x.md>, <docs/adr/NNN-x.md>
Do NOT use / deprecated: <path> | none

## 4. Acceptance criteria (Gherkin, one scenario per behaviour)
Scenario 1: <happy path>
  Given <state, exact data>
  When  <action, exact request or click>
  Then  <exact status / payload / UI text>

Scenario 2: <second behaviour>
  ...

## 5. Examples (input → output)
| # | Input / request | Expected output / response |
|---|-----------------|----------------------------|
| 1 |                 |                            |

## 6. Edge cases and errors
| Case | Expected behaviour |
|------|--------------------|
|      |                    |

## 7. Contract / API changes        (N/A if none)
Endpoint / event / schema:
Request example:
Response example:
Compatibility:   Additive only | Breaking — version bump, old version kept until <date>
Contract file to update: <openapi.yaml | schema file>

## 8. Data changes                   (N/A if none)
Schema change:   <table/column, type, nullable, default>
Migration:       reversible: yes/no · backfill: yes/no · est. rows: <n>
Fixture data:    <tests/fixtures/...>

## 9. UI changes                     (N/A if none)
Design link:     <URL, frame name>
States:          loading · empty · error · success (all required)
Exact copy text: <button labels, messages>
Accessibility:   <keyboard, aria labels>
i18n:            <new keys>

## 10. Security, privacy, compliance
Who may do this:   <roles/permissions>
Personal data:     <fields included/excluded>
Input validation:  <rules>
Audit log:         <event + fields> | none
Secrets / config:  none | <env var NAME> (exists in all envs: yes/no)

## 11. Non-functional requirements
Performance:   <e.g. p95 < 300 ms at 50 req/s> | N/A
Limits:        <e.g. max 50k rows> | N/A
Observability: <log event + fields, metric names> | none

## 12. Must NOT change (regression scope)
- <existing behaviour>; guarded by <tests/...::test_...>

## 13. Change boundaries
Allowed to change:  <paths>
Must not change:    <paths> (CI config, dependencies, auth, migrations unless §8)
Size budget:        ≤ <n> files, ≤ <n> changed lines excl. tests — exceed → stop and comment

## 14. Test plan and verification
Unit:        <what to cover>
Integration: <what to cover>
E2E journey: <user journey> | N/A
Commands that must pass:
  bash scripts/verify.sh
Manual check (reviewer, ≤ 5 min): <steps>

## 15. Dependencies and order
Merge order: <this> → <KEY> → <KEY> | independent
Can merge independently: yes (additive / behind flag) | no — reason

## 16. Rollout and rollback
Rollout:   <flag stages> | direct
Rollback:  <flag off | revert commit | data steps>

## 17. Out of scope
- <explicit exclusions>

## 18. Open questions and assumptions
Open questions:  none        ← must be "none" before the label claude-ready
Assumptions:     <list>

## 19. Definition of Done
- [ ] All scenarios in §4 and cases in §6 have named, passing tests
- [ ] §12 regression tests still pass; baseline compared
- [ ] Contract check passes (or breaking change approved in §7)
- [ ] Within §13 boundaries and size budget
- [ ] Logs/metrics from §11 present
- [ ] PR report complete; reviewer agent APPROVE-RECOMMENDED; human approval
```

For a **Bug fix**, put the repro in §1: steps, Expected, Actual.

## Labels

| Label | Set by | Meaning |
|---|---|---|
| `claude-scope` | Human or BRD breakdown | Ask Claude to check readiness and post an implementation plan |
| `claude-ready` | Human or `ticket-scoping` | Meets the Definition of Ready; Claude may implement it |
| `claude-in-progress` | Claude | A run is working on it (status In Progress) |
| `claude-pr-ready` | Claude | Draft PR open, verification passed (status In Review) |
| `claude-blocked` | Claude | Unclear or not ready; numbered questions in a comment (status To Do) |
| `claude-failed` | Claude | Could not pass verification in 3 attempts (status To Do) |
| `claude-created` | Claude | Ticket was created by `brd-to-jira-breakdown` |

## Flow

BRD → `brd-to-jira-breakdown` (human approves) → tickets with `claude-scope`
→ `ticket-scoping` posts a plan → `claude-ready` (or `claude-blocked` with questions)
→ implementation run → In Review (`claude-pr-ready`) → human merges → Done
