# PR template guidelines

## What a good template optimizes for

1. **Author time**: under about 60 seconds to fill.
2. **Reviewer context**: reason for the change, verification, and review
   starting point.
3. **Traceability**: every PR links to the issue or discussion that motivated it.

## Section guide

| Section | Purpose | Prompt style |
| --- | --- | --- |
| What and why | The problem and approach in 2 to 5 sentences | "Why needed?" |
| Linked issues | Auto-close and traceability | `Closes #` |
| Type of change | Drives labels and review depth | One checkbox, tick one |
| How it was tested | Reviewer confidence | Exact commands and results |
| Checklist | Cheap, verifiable gates | Named commands, not adjectives |
| Notes for reviewers | Risk, tradeoffs, review order | Optional, free text |

## Checklist item quality

- Good: "`ctest --output-on-failure` passes locally"
- Good: "Public API changes are documented in `docs/api.md`"
- Bad: "Code is clean"
- Bad: "I have tested my changes"

If an item cannot be checked in under a minute, move it to CI.

## Breaking changes

Add one explicit line to the type-of-change list for breaking changes and ask
for a migration note. This is the most valuable checkbox for library repos.

## Per-type templates

- `feature.md`: motivation, design, API or behavior changes, docs, tests.
- `bugfix.md`: root cause, fix rationale, regression test, affected versions.
- `docs.md`: what pages, what was wrong, preview or build check.

## GitHub mechanics

- Single template: repo root, `docs/`, or `.github/`; named
  `pull_request_template.md` (case-insensitive).
- Multiple templates: `PULL_REQUEST_TEMPLATE/` in one of those locations.
  Select with `?template=name.md`. There is no PR template chooser.
- Templates are read from the default branch.
- HTML comments are not rendered, so they are safe for instructions.
- Templates cannot set labels, assignees, or reviewers. Use CODEOWNERS and
  labeler workflows for that.
