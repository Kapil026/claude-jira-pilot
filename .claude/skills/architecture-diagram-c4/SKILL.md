---
name: architecture-diagram-c4
description: Create C4 architecture diagrams (context, container, component) of a repository as PlantUML source plus rendered SVG/PNG, saved under docs/architecture/. Use when asked for an architecture diagram, C4 or PlantUML diagram, or a module map of a codebase.
---
# C4 architecture diagram (PlantUML)

Output lives in the repo so it stays reviewable and versioned:
```text
docs/architecture/
  c4-context.puml      # system + people + external systems
  c4-container.puml    # deployable units: apps, APIs, databases, queues
  c4-component.puml    # inside ONE container: modules and how they call each other
  *.svg / *.png        # rendered output
  README.md            # one paragraph per diagram + date and commit it reflects
```
Draw only the levels the request needs. A module map for a large repo = component level.

## 1. Analyse (cheaply)
- Start from `README`, root `CLAUDE.md` map, build files (`pyproject.toml`, `package.json`,
  `pom.xml`, `docker-compose.yml`, Helm/Terraform), and entry points (app factory, `main`).
- For large repos use a search subagent to list modules and their imports; do not read every file.
- Record for each element: name, technology, one-line responsibility, and the evidence path.
- External systems: only those the code actually calls (HTTP clients, SDKs, env vars naming hosts).
  Write them generically ("Payment provider") unless the user wants product names.

## 2. Write the .puml
Use the **bundled** C4 library (works offline). Do not `!include` from URLs.
```plantuml
@startuml
!include <C4/C4_Container>
title <System> — container view
Person(user, "API client", "Calls the REST API")
System_Boundary(sys, "<System>") {
  Container(api, "Task API", "Python, FastAPI", "Task CRUD over HTTP")
  ContainerDb(db, "Store", "In-memory", "Holds tasks")
}
Rel(user, api, "Uses", "HTTPS/JSON")
Rel(api, db, "Reads/writes")
LAYOUT_WITH_LEGEND()
@enduml
```
Rules:
- `Person` stays **outside** `System_Boundary`.
- Component view: `!include <C4/C4_Component>` and `Container_Boundary(...) { Component(...) }`.
- Every element has a technology and a description; every `Rel` has a verb label.
- Only show what the code proves. Unknown → leave it out and mention it in README.md.
- Keep it readable: ≤ ~15 elements per diagram; split by container if larger.

## 3. Render
```bash
bash .claude/skills/architecture-diagram-c4/scripts/render.sh docs/architecture
```
The script installs PlantUML from the OS package manager if missing, renders SVG and PNG,
and exits non-zero on any syntax error. Fix errors and re-run until clean.

## 4. Check and deliver
- Open the PNG and check: labels readable, no overlapping boxes, arrows go the right way.
- Write `docs/architecture/README.md`: what each diagram shows, the commit it reflects, gaps.
- In a ticket run: commit the files on the ticket's branch. Asked in chat: share the PNG/SVG
  and offer to commit.
