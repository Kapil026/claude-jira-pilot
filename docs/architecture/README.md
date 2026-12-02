# Architecture diagrams

C4 diagrams generated with the `architecture-diagram-c4` skill. Source is `.puml`;
`.svg` and `.png` are rendered by `.claude/skills/architecture-diagram-c4/scripts/render.sh`.

| Diagram | Shows |
|---|---|
| `c4-container.*` | The Task API, its in-memory store, the API client, and CI |
| `c4-component.*` | Inside the Task API: app factory, routes, service, models and how they call each other |

Reflects the code on `main` at the start of the `claude/add-scoping-qa-brd-c4-skills` branch.

Not shown: no database, queue or external service exists yet. Add them here when they do.
