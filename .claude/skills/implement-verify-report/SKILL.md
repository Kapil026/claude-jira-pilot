---
name: implement-verify-report
description: The fixed build loop for every Jira ticket after intake - plan, test first, implement, run scripts/verify.sh, self-review against acceptance criteria, open a draft PR with the report, update Jira. Use after ticket-intake and a task-type skill are loaded.
---
# Implement → verify → report

## 1. Plan (no code yet)
Write a short plan for yourself: files to change, the existing pattern you will copy (path),
and one test per acceptance criterion (planned test names). If the plan touches anything the
ticket lists as out of scope, use **Stop: blocked** from `ticket-intake`.

## 2. Test first
Write the tests for the acceptance criteria. Run them. For bug fixes and new behaviour they
must FAIL for the expected reason before you change source code. Record the failing output.

## 3. Implement
Smallest change that makes the tests pass. Follow the task-type skill and `.claude/rules/`.
No drive-by refactors, renames or formatting changes in untouched code.

## 4. Verify
Run `bash scripts/verify.sh`.
- Exit 0 → continue.
- Non-zero → fix and re-run. Maximum **3** verify attempts after implementation.
  Still failing → **Stop: failed** in `ticket-intake`. Never weaken, skip or delete a test to pass.

## 5. Self-review the diff
Run `git diff main...HEAD` and check:
- [ ] Every acceptance criterion has a named test that passed.
- [ ] Only files in scope changed.
- [ ] No `# noqa`, `# type: ignore`, `print`, commented-out code or TODOs added.
- [ ] Error messages and status codes match the ticket exactly.
Fix anything that fails, then re-run verify.

## 6. Commit, push, PR
- Branch: `claude/<ISSUE-KEY>-<short-slug>` (lowercase).
- Commit message: `<ISSUE-KEY>: <ticket summary>`.
- Open a **draft** PR titled `<ISSUE-KEY>: <ticket summary>` with the body built by the `pr-report` skill.

## 7. Update Jira
Follow **Finish: PR ready** in `ticket-intake`.
