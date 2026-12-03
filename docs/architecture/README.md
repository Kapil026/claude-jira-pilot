# Architecture diagrams

C4 diagrams generated with the `architecture-diagram-c4` skill. Source is `.puml`;
`.svg` and `.png` are rendered by `.claude/skills/architecture-diagram-c4/scripts/render.sh`.

## The automation platform (Jira ticket → draft PR)

| Diagram | Level | Audience and content |
|---|---|---|
| `pipeline-c4-context.*` | C4 L1 — Context | Business view: who uses the platform and which systems it integrates with (Jira, Confluence, GitHub, identity provider) |
| `pipeline-c4-container.*` | C4 L2 — Container | Engineering view: the deployable parts grouped into three trust zones (Atlassian Cloud, Anthropic Cloud, GitHub Cloud), with the protocol on every integration |
| `pipeline-c4-component-session.*` | C4 L3 — Component | Inside one cloud session sandbox: the skills, hooks, deny rules and the `verify.sh` quality gate |
| `pipeline-sequence-ticket-to-pr.*` | Sequence | End-to-end data flow with the five gates, including both paths where a run stops without a PR |

### Security boundaries shown
- **Trust zones** are drawn as the three boundary blocks in the container view. Nothing crosses
  a zone except over the labelled integration.
- **Least privilege**: the session reaches Jira over OAuth as the task owner, so the user's own
  Jira project permissions apply; GitHub access comes from the GitHub App installation.
- **Secret handling**: the trigger bearer token lives in the Jira Automation rule; test-mode
  credentials are network secrets the sandbox uses but cannot read.
- **Blast radius**: one ephemeral sandbox per ticket, destroyed after the run; deny rules block
  force pushes and edits to CI config, the verify script, settings and `.env` files; branch
  protection keeps `main` behind required checks and a required human approval.

## The sample application in this repo

| Diagram | Shows |
|---|---|
| `c4-container.*` | The Task API, its in-memory store, the API client, and CI |
| `c4-component.*` | Inside the Task API: app factory, routes, service, models and how they call each other |

## Regenerating

```bash
bash .claude/skills/architecture-diagram-c4/scripts/render.sh docs/architecture
```

Rendered with PlantUML 1.2020.02 and its bundled C4 library. That build predates nested
boundaries and element tags, so trust zones are drawn as sibling `System_Boundary` blocks.
If PlantUML is upgraded past 1.2021, the zones can become nested `Boundary(...)` blocks.

Reflects `main` as of the "Add Jira-to-PR platform architecture diagrams" commit.
Not shown: self-hosted runners and VPN-reachable internal systems, which this pilot does not use.
