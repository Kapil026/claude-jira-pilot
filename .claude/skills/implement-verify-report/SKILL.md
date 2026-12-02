---
name: implement-verify-report
description: The fixed build loop for every Jira ticket after intake - plan, baseline, test first, implement, run scripts/verify.sh, self-review against acceptance criteria, open a draft PR with the report, update Jira. Use after ticket-intake and a task-type skill are loaded.
---
# Implement → verify → report

## 1. Plan (no code yet)
- If the ticket has a `[Claude Implementation Plan]` comment (from `ticket-scoping`), start
  from it. Re-check it against the current code; if the code has moved on, adjust and note why.
- Otherwise write a short plan: files to change, the pattern you will copy (path), and the
  planned tests per acceptance criterion.
- Anything outside the ticket's change boundaries → **Stop: blocked** in `ticket-intake`.

## 2. Baseline and test design
Follow `test-design-and-regression` steps 1–3: record the baseline, write the test list
(positive, negative, boundary per AC, plus edge cases and must-not-change guards).

## 3. Test first
Write those tests. Run them. For bug fixes and new behaviour they must FAIL for the
expected reason before you change source code. Record the failing output for the PR.

## 4. Implement
Smallest change that makes the tests pass. Follow the task-type skill and `.claude/rules/`.
No drive-by refactors, renames or formatting changes in untouched code.

## 5. Verify
Run `bash scripts/verify.sh`.
- Exit 0 → continue. Compare with the baseline: no previously passing test may fail.
- Non-zero → fix and re-run. Maximum **3** verify attempts after implementation.
  Still failing → **Stop: failed** in `ticket-intake`. Never weaken, skip or delete a test to pass.

## 6. Self-review the diff
Run `git diff origin/main...HEAD --stat` then the full diff, and check:
- [ ] Every acceptance criterion and edge case appears in the traceability matrix with a passing test.
- [ ] Only files inside the ticket's change boundaries changed; size within budget.
- [ ] No `# noqa`, `# type: ignore`, `print`, commented-out code or TODOs added.
- [ ] Error messages and status codes match the ticket exactly.
- [ ] No secrets, tokens or real personal data anywhere in code, tests or text.
Fix anything that fails, then re-run verify.

## 7. Commit, push, PR
- Branch: `claude/<issue-key>-<short-slug>` (lowercase).
- **Every** commit message starts with the key in brackets — initial work, fixes, review
  follow-ups alike:
  ```text
  [SCRUM-6] Return 404 for missing task in GET /tasks/{id}

  - Translate TaskNotFoundError to 404, as update_task does
  - Add regression test for the missing-id case
  ```
- Open a **draft** PR titled `[<KEY>] <ticket summary>` with the body from `pr-report`.
- One ticket per run, one PR per ticket. Never merge your own PR.

## 8. Update Jira
Follow **Finish: PR ready** in `ticket-intake`.
