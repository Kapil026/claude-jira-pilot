---
name: ticket-intake
description: First step of every Jira-to-PR run. Reads the Jira ticket, checks it is eligible and complete, picks the task-type skill, and updates Jira status and labels. Use at the start of any run that is given a Jira issue key.
---
# Ticket intake

Jira site: kapilkumar9514.atlassian.net · Project: SCRUM. Use the Atlassian connector for every Jira action.

## 1. Read the ticket
Fetch the issue with its description, labels and status. The description follows the template in
`docs/jira-ticket-template.md`. Pull out: Task type, Repository, Context, Acceptance criteria,
Repro steps (bugs), Out of scope.

## 2. Eligibility check — ALL must be true
- Repository is this repo.
- Task type is one of: `Bug fix`, `Feature by pattern`, `Unit tests` (the skills that exist).
- Every acceptance criterion can be checked by a test or a command.
- Bug fixes have repro steps and an expected result.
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
