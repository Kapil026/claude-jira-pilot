---
name: ticket-scoping
description: Scope a Jira Story or Sub-task before any code is written - gather ticket, parent and linked context, check it against the ticket template, stop with questions if anything is ambiguous, otherwise post a technical implementation plan as a Jira comment and mark the ticket claude-ready. Use when asked to scope, plan, or check readiness of a Jira ticket, or when a ticket has the label claude-scope.
---
# Ticket scoping and implementation plan

Research and planning only. **No code changes, no branches, no PRs.**
Use the Atlassian connector for every Jira action. Template: `docs/jira-ticket-template.md`.

## Phase 1: Gather ticket context
1. Fetch the ticket: summary, description, type, status, priority, labels, components, attachments.
2. Read **all comments**. They often hold decisions that are not in the description.
3. Walk the hierarchy:
   - Sub-task → fetch the parent Story. Story → fetch its Epic.
   - Fetch sibling tickets under the same parent to see how this one fits.
   - Fetch linked issues (blocks / is blocked by / relates to).
4. Open any linked design doc, ADR or Confluence page the ticket references.

## Phase 2: Gather code context (cheaply)
1. Confirm the repository from §0 of the ticket. Wrong repo, or the change spans repos
   not listed → this is an ambiguity (Phase 3).
2. Start from the ticket's **Entry points** and **Reference to copy**. Read the root
   `CLAUDE.md` map and the module `CLAUDE.md` if one exists. Do not read whole directories.
3. For "where is X used?" questions across the repo, use a search subagent and keep only its answer.
4. Map callers and callees of what will change, the tests that cover it today, and
   recent commits touching those files (`git log -n 10 -- <path>`).

## Phase 3: Readiness check — stop if ANY of these is true
- A required template section is empty or missing, rather than `N/A` with a reason.
- Acceptance criteria are absent, not testable, or not in Given/When/Then form.
- §6 Edge cases or §12 Must-not-change is missing for a behaviour change.
- More than one reasonable technical approach exists and the ticket picks none.
- Dependencies on other teams, tickets or services are unclear or unmet (§0, §15).
- Scope is too big for one PR: over the §13 size budget, or more than one repo per ticket.
- The ticket, its parent and linked tickets contradict each other.
- §18 Open questions is not `none`.
- It touches auth, payments, secrets, migrations or infrastructure without Risk = High
  and a named reviewer.

**If stopping:** post one comment starting with `[Claude Scoping] Questions`, listing
numbered, specific questions the reporter can answer in one line each. Labels: remove
`claude-scope` and `claude-ready`, add `claude-blocked`. End the run.

Resolve what you can yourself first (code, history, linked docs). Only ask what you truly cannot.

## Phase 4: Write the plan
Use exactly this structure, kept short:

```text
[Claude Implementation Plan] <KEY> — <summary>

Objective: <1–2 sentences>

Current code: <what the relevant code does today, 2–4 bullets with paths>

Approach: <strategy in 2–4 bullets; name the reference implementation being copied>

Files to change:
| File | Change | Why |

Steps:
1. ...

Acceptance criteria → work → test:
| AC | Implemented in | Test name (planned) |

Edge cases and hotspots: <bullets: error paths, boundaries, concurrency, backward compatibility>

Regression guard: <existing tests that must stay green; new regression tests to add>

Risks: <bullets with mitigation>

Size estimate: <files, approx changed lines> vs budget <from §13>
Confidence: High | Medium | Low — <one line: what was assumed vs specified>
```

Validate before posting:
- Every acceptance criterion and every §6 edge case maps to a step and a planned test.
- The plan copies existing patterns and stays inside §13 boundaries.
- Size is within budget. If it is not, recommend a split instead of posting a plan.

## Phase 5: Post and label
1. Post the plan as a Jira comment.
2. Confidence **High** → labels: remove `claude-scope`, add `claude-ready`.
   Confidence **Medium/Low** → remove `claude-scope`, add `claude-blocked`, and add the
   assumptions that need confirming as numbered questions at the end of the comment.
3. Do not change the ticket's description, assignee or other fields.

The implementation run (`ticket-intake`) uses the latest `[Claude Implementation Plan]`
comment as its starting plan.
