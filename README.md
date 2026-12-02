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
- `.claude/agents/pr-reviewer.md` – independent PR reviewer (severity-tagged comments + verdict)
- `.claude/settings.json` – deny rules + hooks (install on start, format on edit, verify before stop)
- `docs/jira-ticket-template.md` – the enterprise ticket template, labels and flow
- `docs/scheduled-task-prompt.md` – prompts for the implementation, scoping and review tasks
- `docs/architecture/` – C4 diagrams (PlantUML source + rendered)

### Skills
| Skill | When it runs |
|---|---|
| `brd-to-jira-breakdown` | On request: BRD/PRD → Epic → Stories → one ticket per repo (approval required) |
| `ticket-scoping` | Before coding: readiness check, questions or an implementation plan on the ticket |
| `ticket-intake` | Start of every implementation run: read, check, claim the ticket |
| `bugfix-with-repro` · `feature-by-pattern` · `add-unit-tests` | Task-type specific steps |
| `test-design-and-regression` | Every run: positive/negative/boundary tests, regression guards, traceability |
| `implement-verify-report` | Every run: test first, implement, verify, `[KEY]` commits, draft PR |
| `pr-report` | Every run: PR description, CHANGELOG/MIGRATION notes |
| `architecture-diagram-c4` | On request: C4 diagrams of the codebase |
