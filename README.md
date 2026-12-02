# claude-jira-pilot

A small FastAPI task API used to pilot **Jira ticket → Claude Code cloud session → tested draft PR**.

## Run locally
```bash
bash scripts/setup.sh
bash scripts/verify.sh            # lint, format, types, tests + coverage
uvicorn taskapi.main:app --reload # optional; needs `pip install uvicorn`
```

## API
| Method | Path | Notes |
|---|---|---|
| POST | `/tasks` | create; `title` required, `priority` low/medium/high |
| GET | `/tasks` | list; `?sort=priority` orders high → low |
| GET | `/tasks/{id}` | one task |
| PATCH | `/tasks/{id}` | partial update |
| DELETE | `/tasks/{id}` | delete |

## How Claude works on this repo
- `CLAUDE.md` – always-loaded project rules (kept under 200 lines)
- `.claude/rules/` – rules that load only for matching paths
- `.claude/skills/` – intake, the build loop, the PR report, and one skill per task type
- `.claude/agents/pr-reviewer.md` – independent PR reviewer
- `.claude/settings.json` – deny rules + hooks (install on start, format on edit, verify before stop)
- `docs/jira-ticket-template.md` – how to write a ticket Claude can do
- `docs/scheduled-task-prompt.md` – the prompt for the scheduled task
