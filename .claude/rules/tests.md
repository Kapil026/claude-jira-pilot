---
paths:
  - "tests/**"
---
# Test conventions

- File per module: `tests/test_<module>.py`. API tests go in `tests/test_tasks_api.py` style files.
- Use the `client` fixture for HTTP tests; it gives a fresh app and empty store per test.
- Pure domain tests construct `TaskStore()` or `Task(...)` directly; no HTTP client.
- Name tests `test_<behaviour>_<expected>`; one behaviour per test; Arrange / Act / Assert separated by blank lines.
- Assert exact status codes and exact JSON bodies, not just "truthy".
- Every test function has a `-> None` return annotation (mypy strict).
