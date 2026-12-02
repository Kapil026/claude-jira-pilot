---
name: add-unit-tests
description: Add unit tests for existing code to cover its behaviour. Use when the ticket's Task type is "Unit tests". Production code must not change.
---
# Add unit tests

1. **Do not change production code.** Only files under `tests/` may change. If a test reveals a bug,
   keep the test marked with `pytest.mark.xfail(reason="<ISSUE-KEY>: <bug>", strict=True)`, and mention it
   in the PR's Risks section so a bug ticket can be raised.
2. **Read the code under test** and its docstring. List the behaviours: normal cases, ordering, ties,
   empty input, boundaries, and that inputs are not mutated when the docstring promises it.
3. **One test per behaviour**, named for the behaviour. Build inputs directly (`Task(...)`, `TaskStore()`);
   no HTTP client for pure functions. Put them in `tests/test_<module>.py`.
4. **Coverage:** run `python3 -m pytest --cov=taskapi.domain --cov-report=term-missing` and confirm the
   target lines named in the ticket are covered. Paste the relevant coverage lines in the PR.
5. Continue with step 4 (Verify) of `implement-verify-report`.
