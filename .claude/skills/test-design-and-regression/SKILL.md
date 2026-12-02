---
name: test-design-and-regression
description: Design and write the tests for a Jira ticket - positive, negative and boundary tests for every acceptance criterion, a traceability matrix, and regression protection for existing behaviour. Use during implementation of any ticket, when adding tests, or when asked for QA of a change.
---
# Test design and regression

Goal: prove the new behaviour works **and** prove nothing that worked before is broken.
Write tests in the repo's existing style (`.claude/rules/tests.md`).

## 1. Baseline (before changing anything)
Run the full suite on the unchanged branch and record the result:
```bash
python3 -m pytest -q 2>&1 | tail -n 3
```
Any test already failing is **pre-existing**. List it in the PR under Risks; do not fix it
unless the ticket asks, and never hide it.

## 2. Build the test list from the ticket
For **each acceptance criterion** (§4) write at least:
| Kind | What it proves |
|---|---|
| Positive | Valid input gives the exact expected output |
| Negative | Invalid input gives the exact expected error (status, body, message) |
| Boundary | Values at the edges: empty, zero, one, max, max+1, None, unicode, very long |

Then add one test for **each row of §6 Edge cases**, and check that each §12 Must-not-change
item has a test that guards it. Missing → write it **before** changing code (characterization test).

Always consider, and test where it applies:
- Error paths and exceptions; no internal details leaked to clients
- Input validation, including injection-style strings in text fields
- Exact response schema, status codes and headers
- Ordering and ties; idempotency (same request twice)
- Inputs not mutated when the code promises it
- Concurrency or shared state, only if the code has it

## 3. Traceability matrix (goes in the PR report)
```text
| AC / Case | Tests | Kind | Result |
|---|---|---|---|
| AC1 | test_x_returns_404 | negative | pass |
| AC1 | test_x_returns_task | positive | pass |
| §6 row 2 | test_range_too_large_returns_400 | boundary | pass |
| §12 item 1 | test_list_shape_unchanged | regression | pass |
```
Every AC and every §6 row needs at least one row here. A gap means the ticket is not done.

## 4. Regression suite
- Mark tests that guard core behaviour with `@pytest.mark.regression`: the main happy paths,
  public response shapes, and every bug fix's reproduction test.
- Run the regression suite alone when you need a fast signal:
  `python3 -m pytest -m regression -q`
- Never delete, skip or weaken an existing test to make a change pass. If an existing test
  must change because the ticket changes that behaviour, say so in the PR and name the test.

## 5. Test data
- Build data in the test (factories or fixtures in `conftest.py`); tests must not depend on each other.
- Use synthetic data only. Never real customer data or production identifiers.
- Fixtures for one ticket go in `tests/fixtures/<KEY>/` when they are larger than a few lines.

## 6. Run and analyse
1. Run the new tests; they must fail before the fix (for new behaviour and bugs) and pass after.
2. Run the full suite via `bash scripts/verify.sh`.
3. Compare with the baseline from step 1: no test that passed before may now fail.
4. A failing test is either a **code defect** (fix the code) or a **test defect** (fix the
   test, and explain why in the PR). Flaky (passes on rerun)? Report it; do not retry until green.

## 7. Checklist before the PR
- [ ] Every AC has positive + negative + boundary coverage (or a reason why not)
- [ ] Every §6 edge case and §12 must-not-change item has a test
- [ ] New regression tests are marked `@pytest.mark.regression`
- [ ] Full suite passes; no test that passed in the baseline now fails
- [ ] Traceability matrix is in the PR report
- [ ] No real or sensitive data in fixtures
