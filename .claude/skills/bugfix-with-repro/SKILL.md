---
name: bugfix-with-repro
description: Fix a bug from a Jira ticket that has repro steps and an expected result. Use when the ticket's Task type is "Bug fix".
---
# Bug fix with repro

1. **Reproduce as a test.** Turn the ticket's repro steps into a test named
   `test_<what>_<expected_behaviour>` in the matching test file. Assert the ticket's *expected* result
   exactly (status code and body). Run it and confirm it fails with the *actual* result the ticket describes.
   If it does not fail, the bug is not reproduced: use **Stop: blocked** and say what you observed.
2. **Find the root cause.** Look for a sibling code path that already behaves correctly
   (e.g. another route that handles the same error) and copy its approach.
3. **Smallest fix.** Change only the code path that causes the bug. Do not refactor neighbours.
4. **Regression guard.** Keep the new test. Add one more if the ticket lists a second case.
5. Continue with step 4 (Verify) of `implement-verify-report`.

The PR must state the root cause in one sentence.
