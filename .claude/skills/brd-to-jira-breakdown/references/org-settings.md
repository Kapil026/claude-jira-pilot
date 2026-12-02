# Company settings for brd-to-jira-breakdown

Fill these in per company. Leave a value blank to have Claude ask once (or skip the field).
Do not store credentials here: Jira and Confluence access comes from the Atlassian connector.

| Setting | Value | Notes |
|---|---|---|
| Jira site | kapilkumar9514.atlassian.net | |
| Jira project key | SCRUM | |
| Issue types | Epic → Story → Task | Use Sub-task instead of Task if the project requires it |
| Tracking label | claude-created | Applied to every item this skill creates |
| Planning window for one Epic | one quarter | e.g. "one PI = 5 sprints" |
| Sprint length | 2 weeks | Max size of a Story |
| Child ticket size budget | ≤ 400 changed lines excl. tests, ≤ 8 files | Per PR |
| Required Epic fields | | e.g. Fix version, Components, funding/work ID, priority method |
| Required Story fields | Story points (default 3) | |
| Extra labels | | e.g. planning increment label, intake-review label |
| Priority method | | e.g. WSJF, MoSCoW, or none |
| Confluence space | | For optional publishing |
| Confluence parent page | | Page ID or URL |

## Repositories

| Repo | Owns | Code owner / team |
|---|---|---|
| Kapil026/claude-jira-pilot | Task API (backend) | |
| | | |

## Custom field IDs (only if needed)

| Field name | Field ID |
|---|---|
| | |
