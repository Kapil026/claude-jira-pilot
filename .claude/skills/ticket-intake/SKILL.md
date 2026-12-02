---
name: ticket-intake
description: First step of every Jira-to-PR run. Reads the Jira ticket, checks it is eligible and complete, picks the task-type skill, and updates Jira status and labels. Use at the start of any run that is given a Jira issue key.
---
# Ticket intake

Jira site: kapilkumar9514.atlassian.net · Project: SCRUM. Use the Atlassian connector for every Jira action.

## 1. Read the ticket and its context
1. Fetch the issue: description, labels, status, attachments, and **all comments**.
2. Fetch the **parent** (Story or Epic) and any linked or blocking issues. Sub-tasks rarely
   carry full context on their own.
3. If a `[Claude Implementation Plan]` comment exists (from `ticket-scoping`), the latest one
   is the starting plan.
4. The description follows `docs/jira-ticket-template.md`. Pull out: Task type, Repository,
   Context (entry points, reference to copy), Acceptance criteria, Examples, Edge cases,
   Must-not-change, Change boundaries, Test plan, Out of scope, Open questions.
   Older pilot tickets use the short template; treat missing sections as `N/A` only if the
   ticket is a Tier 1 type and its acceptance criteria are complete.

## 2. Eligibility check — ALL must be true
- Repository is this repo, and the ticket covers only this repo.
- Task type is one of: `Bug fix`, `Feature by pattern`, `Unit tests` (the skills that exist).
- Every acceptance criterion can be checked by a test or a command.
- Bug fixes have repro steps and an expected result.
- Open questions (§18) is `none` or absent.
- Blocking tickets (§0 Blocked by) are Done.
- Nothing touches auth, secrets, CI config, dependencies, or files listed as out of scope.

If any check fails → go to **Stop: blocked**. Do not write code.

## 3. Mark the ticket as started
1. Transition the issue to **In Progress**.
2. Labels: remove `claude-ready`, add `claude-in-progress` (send the full label list; edits replace it).
3. Comment: `Claude started work. Task type: <type>. Branch: <branch name>.`

## 4. Load the task-type skill
| Task type | Skill |
|---|---|
| Bug fix | `bugfix-with-repro` |
| Feature by pattern | `feature-by-pattern` |
| Unit tests | `add-unit-tests` |

Then follow `implement-verify-report`.

## Stop: blocked (ticket problem)
- Comment listing exactly what is missing or ambiguous, as questions the reporter can answer.
- Labels: remove `claude-ready` / `claude-in-progress`, add `claude-blocked`. Status: **To Do**.
- End the run. No branch, no PR.

## Stop: failed (could not finish)
Used by `implement-verify-report` after 3 failed verify attempts.
- Comment: what was tried, the failing check and its last output (short), and the branch name if pushed.
- Labels: replace `claude-in-progress` with `claude-failed`. Status: **To Do**.

## Finish: PR ready
- Transition to **In Review**. Labels: replace `claude-in-progress` with `claude-pr-ready`.
- Comment: PR link, one-line summary, and the verify summary line (`verify: OK`, tests count, coverage).
