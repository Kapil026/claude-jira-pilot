---
name: brd-to-jira-breakdown
description: Turn a BRD or PRD (pasted, attached, or a Confluence link) into a traceable Jira Epic → Story → child-ticket breakdown, where every child ticket is one repo, written in the enterprise ticket template, and classified for Claude. Shows the breakdown for approval before creating anything. Use when asked to break down requirements, a BRD/PRD or a spec into Jira tickets.
disable-model-invocation: true
---
# BRD → Jira breakdown

Produces work items that are **ready to implement**, not process tasks. Every leaf ticket is
one repository, one PR, written in `docs/jira-ticket-template.md`.

Company-specific values (project key, labels, custom fields, sizing rules) live in
`references/org-settings.md`. Read it first. Any value left blank there: ask the user once,
or omit that field. Never invent field IDs, team names or labels.

## Step 1: Read the source
- Confluence link → read it with the Atlassian connector. Attachment or paste → read it directly.
- Also read linked designs, ADRs and any existing Epic the BRD names.

## Step 2: Extract and number
Build this list for yourself; it drives traceability:
- **FR-n** functional requirements, **NFR-n** non-functional (performance, security,
  compliance, accessibility, availability) — each with the BRD section it came from.
- In scope / out of scope, personas, dependencies (teams, systems, data), data and file
  formats, success measures, deadlines.
- **Gaps**: anything vague, contradictory or missing (no measurable target, unknown owner,
  undefined error behaviour). Do not guess these; they become open questions.

## Step 3: Map to systems and repos
For each FR, decide which repositories change (backend, frontend, integration, data, infra).
Use the repo list in `references/org-settings.md`; if a repo cannot be determined, record it as a gap.

## Step 4: Shape the hierarchy
**Epic** — one business outcome. Split into several Epics if it cannot ship within the
company's planning window (see settings; default: one quarter).

**Story** — one coherent slice of user value, completable in one sprint. Group FRs by
feature area or user flow, never by activity (no "Dev story", "Test story").
Keep 1–5 Stories per Epic. Attach each NFR to the Story it most affects.

**Child tickets** — one per **repository** touched by the Story, each sized to one PR
(default: ≤ 400 changed lines excluding tests). Order them by dependency:
contract/backend → integrations → frontend. Testing, regression and documentation are
**part of every child ticket's Definition of Done**, not separate tickets.

Optional non-code tickets (only if the BRD needs them): design spike, UAT, data migration
run, release readiness. Mark these `Claude-eligible: No`.

## Step 5: Write each ticket
- **Epic description**: objective, FR/NFR list mapped, in/out of scope, personas,
  dependencies with owners, solution approach link, success measure, cost of delay.
  Epic acceptance criteria: 3–8 Given/When/Then lines, business-level and testable.
- **Story description**: `As a <persona>, I want <capability>, so that <benefit>.`, the
  FR/NFR ids it covers, Given/When/Then acceptance criteria, contract summary if repos interact.
- **Child ticket**: the full enterprise template (§0–§19). Fill what the BRD supports;
  write `N/A — <reason>` for sections that do not apply; put every unknown in §18 Open
  questions. Classify in §0: Task type, Risk, Claude-eligible (Yes only for the Task types the
  repo has skills for, with §18 = none).

## Step 6: Validate (Definition of Ready)
For each Epic, Story and child ticket check:
- [ ] Every FR and NFR maps to at least one Story and one child ticket (no orphans, no duplicates).
- [ ] Every acceptance criterion is measurable; no undefined acronyms.
- [ ] Each child ticket is one repo, one PR, within the size budget, with dependencies and merge order.
- [ ] Out of scope is explicit at every level.
- [ ] All BRD gaps appear as open questions on the right ticket.
- [ ] Required company fields from settings are filled or flagged.

## Step 7: Present for approval — required
Show, in the chat:
1. Settings used (table: setting → value → source).
2. Traceability matrix: `FR/NFR → Story → child tickets`.
3. The hierarchy: Epic, Stories (title, story text, AC, FR/NFR ids), child tickets
   (title, repo, task type, risk, Claude-eligible, depends on).
4. Open questions grouped by owner.

Ask: correct grouping? anything to add, remove or merge? accurate criteria?
**Create nothing until the user explicitly approves.** Revise and re-present on feedback.

## Step 8: Create in Jira (after approval)
1. Create the Epic, then Stories (parent = Epic), then child tickets (parent = Story, or
   linked, depending on the project's hierarchy).
2. Add issue links for dependencies ("blocks" / "is blocked by") in merge order.
3. Apply the tracking label from settings (default `claude-created`) to every created item.
   Add `claude-scope` to child tickets marked Claude-eligible, so `ticket-scoping` checks them next.
4. Verify with one JQL search that every created item exists and carries the label.
5. Report: created keys as a tree, and the open questions still blocking tickets.

## Step 9: Publish (optional)
If the user asks, publish the approved breakdown and traceability matrix to Confluence
(space and parent page from settings) and link it from the Epic.

## Do not
- Create tickets without explicit approval.
- Create activity-only sub-tasks (Planning / Dev / Test / UAT) for code work.
- Put more than one repository in a child ticket.
- Hard-code company domains, field IDs or credentials: use the settings file and the connector.
