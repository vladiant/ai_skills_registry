---
name: github-pr-template
description: >-
  Create or improve a GitHub pull request template
  (.github/pull_request_template.md or .github/PULL_REQUEST_TEMPLATE/ with
  several templates). Use when the user asks for a PR template, pull request
  checklist, or per-type PR templates such as feature, bugfix, or docs. Do not
  use for issue templates or FUNDING.yml.
---

# GitHub Pull Request Template

Produce a PR template that helps the author explain the change and the reviewer
review it, in under a minute of author effort. Short beats exhaustive.

## Step 1: Inspect the repo, then ask only what is missing

Read CONTRIBUTING, the README, CI config, and existing templates. Infer the
language, toolchain, test and lint commands, changelog and commit conventions,
documentation location, and branch protections. Ask one short batch for what
remains unknown:

1. Single template or several (feature, bugfix, docs, release)?
2. Required checks before review (tests, linters, sanitizers, benchmarks)?
3. Is there a changelog or docs update convention?
4. Does the repo use issue linking keywords (`Closes #123`)?

If the user says "just do it", use the defaults in `assets/` and list the
assumptions at the end.

## Step 2: Design principles

Read `references/guidelines.md` before drafting. The short version:

- Use this section order: **What and why**, **Linked issues**, **Type of
  change**, **How it was tested**, **Checklist**, **Notes for reviewers**.
- Prompt for the *why*, not a restatement of the diff.
- Use HTML comments (`<!-- -->`) for hidden instructions.
- Make checklist items verifiable and repository-specific. Avoid vague items
  like "code is clean".
- Keep the checklist to about six items. Extra items are often checked without
  review.
- Use `Closes #` / `Fixes #` placeholders so GitHub auto-links and closes issues.
- No secrets, internal-only URLs, assignee directives, or label directives.
- Plain Markdown only. Pull request templates are not YAML forms.

## Step 3: Pick the structure

- **One template**: write `.github/pull_request_template.md` from
  `assets/pull_request_template.md`.
- **Several templates**: create `feature.md`, `bugfix.md`, and `docs.md` under
  `.github/PULL_REQUEST_TEMPLATE/` from the matching assets. GitHub has no PR
  template chooser; authors select one with `?template=feature.md`. Also keep a
  default template, explain the query parameter, and offer wording for
  `CONTRIBUTING.md`.

Allowed locations for a single template are the repository root, `docs/`, or
`.github/`. Filenames are case-insensitive. Prefer `.github/` unless the repo
already uses another location.

## Step 4: Adapt, write, check

1. Replace every `[PLACEHOLDER]` with real values such as commands and paths.
2. Delete sections the repo does not need. Remove irrelevant checklist items.
3. Write with the Write tool.
4. Self-check with this command, which must print nothing:

```bash
grep -nE '\[[A-Z][A-Z0-9_ ]{2,}\]' \
  .github/pull_request_template.md \
  .github/PULL_REQUEST_TEMPLATE/*.md 2>/dev/null
```

Also confirm the file renders as valid Markdown, with balanced HTML comments
and spaces inside `- [ ]` task syntax.

## Step 5: Report

Use at most five lines for files created, assumptions, the `?template=` note,
and the reminder that templates apply only from the default branch.

## Anti-patterns

- A 25-item checklist nobody reads.
- Generic items that do not name the repo's real commands.
- Repeating the commit log in the template body.
- Leaving `[PLACEHOLDER]` text in the delivered file.
- Promising a template chooser UI for pull requests. It does not exist.
