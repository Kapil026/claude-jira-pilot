# taskapi

Small task-tracking REST API. Python 3.11+, FastAPI, Pydantic v2, pytest. In-memory store, no database.
This repo is worked on by Claude Code from Jira tickets in project SCRUM; every change ends as a draft PR.

## Map
- `src/taskapi/main.py` app factory (`create_app`)
- `src/taskapi/api/` HTTP routes, one module per resource (`tasks.py`)
- `src/taskapi/domain/` models (`models.py`) and business logic (`service.py`)
- `tests/` mirrors `src/`; API tests use the `client` fixture from `tests/conftest.py`

## Commands
- Setup: `bash scripts/setup.sh`
- Verify (must pass before any PR): `bash scripts/verify.sh`
- One test: `python3 -m pytest tests/test_tasks_api.py::test_name -q`

## Always
- Start from the Jira ticket. Its acceptance criteria are the spec; do not add features it does not ask for.
- Copy the closest existing pattern in this repo, and name the file you copied in the PR.
- Every behaviour change gets a test. Bug fixes get a failing test first.
- Keep type hints complete; `mypy --strict` must pass.

## Never
- Edit `.github/workflows/`, `.claude/settings.json`, `scripts/verify.sh` or any `.env` file.
- Add or upgrade dependencies unless the ticket is a dependency task.
- Silence lint or type errors with `# noqa` or `# type: ignore`.
- Push to `main` or force-push. Work on the `claude/` branch you are given.
- Change files outside the scope the ticket lists. If the fix needs it, stop and comment on the ticket.

## Done means
`scripts/verify.sh` exits 0, every acceptance criterion maps to a named test, and the PR description
follows `.github/pull_request_template.md`.
