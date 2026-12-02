---
name: pr-report
description: Builds the pull request description (the verification report) for a Claude PR from a Jira ticket, plus CHANGELOG and migration notes when needed. Use when opening or updating a PR.
---
# PR report

Fill `.github/pull_request_template.md` exactly. Every section is required; write "None"
rather than deleting a section. Keep it factual and short: bullets over paragraphs,
no marketing words, no emoji, English only.

## Sections
- **Title**: `[KEY] <imperative summary>`, e.g. `[SCRUM-6] Return 404 for missing task`.
- **Ticket**: link to the Jira issue, task type, skill used, size label (see below).
- **What / Why / How**:
  - What: 1–3 sentences on the change.
  - Why: the problem from the ticket, and who it affects.
  - How: bullets; name the file whose pattern you copied; feature flags, config, migrations.
- **Traceability matrix**: from `test-design-and-regression` step 3. Every AC, edge case and
  must-not-change item, with test name, kind and result.
- **Test-first evidence** (bugs and new behaviour): the failing test name and its one-line
  failure before the fix.
- **Verification run**: the `===== verify summary =====` block from the last
  `scripts/verify.sh` run, verbatim. Add the baseline comparison: "no previously passing test fails".
- **Scope check**: changed files; "Outside ticket scope: none" or each file with its reason.
- **Risks / Rollback**: specific risks with mitigation, and exact rollback steps (flag off,
  revert commit, data fix). "None" only for test-only changes.
- **Docs**: list what was updated, or "None needed":
  - `CHANGELOG.md` under `## [Unreleased]` for any user-visible change
    (Keep a Changelog headings: Added / Changed / Deprecated / Removed / Fixed / Security).
  - `MIGRATION.md` for any breaking change: what broke, steps to migrate, rollback.
  - README or API docs when an interface changed.
- **Release note**: one user-facing line, or "None (internal change)".
- **Session**: the Claude session link if available.

## Size label
Count changed lines excluding tests: `size:S` ≤ 200, `size:M` ≤ 600, else `size:L`.
`size:L` needs a sentence explaining why it was not split.

## Never include
Secrets, tokens, real personal data, internal hostnames or screenshots showing them.
