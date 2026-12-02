---
name: pr-report
description: Builds the pull request description (the verification report) for a Claude PR from a Jira ticket. Use when opening or updating a PR.
---
# PR report

Fill `.github/pull_request_template.md` exactly. Every section is required; write "None" rather than deleting a section.

- **Ticket**: `[KEY](https://kapilkumar9514.atlassian.net/browse/KEY)`, task type, skill used.
- **What changed and why**: 2–4 plain sentences. Name the file whose pattern you copied.
- **Acceptance criteria → evidence**: one table row per criterion, in the ticket's order:
  criterion (short), `tests/file.py::test_name`, `pass`. A criterion without a test is not done.
- **Test-first evidence** (bugs and new behaviour): the failing test name and the one-line failure
  message from step 2 of `implement-verify-report`.
- **Verification run**: paste the `===== verify summary =====` block from the last `scripts/verify.sh` run verbatim.
- **Scope check**: list changed files; state "Outside ticket scope: none" or list them with the reason.
- **Risks and things to check**: specific, short. "None" is allowed only for test-only changes.
- **Session**: the session link, if available from `CLAUDE_CODE_REMOTE_SESSION_ID`.

Keep it factual. No marketing words, no emoji.
