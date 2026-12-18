---
name: github-pr-template
description: Create or improve a GitHub pull request template (.github/pull_request_template.md or .github/PULL_REQUEST_TEMPLATE/ with several templates). Use when the user asks for a PR template, pull request checklist, or per-type PR templates such as feature, bugfix, or docs. Do not use for issue templates or FUNDING.yml.
---

# GitHub Pull Request Template

Produce a PR template that helps the author explain the change and helps the reviewer review it, in under a minute of author effort. Short beats exhaustive.

## Step 1: Inspect the repo, then ask only what is missing

Read CONTRIBUTING, the README, CI config, and any existing template. Infer: language and toolchain, test command, lint/format command, changelog convention, commit convention (for example Conventional Commits), whether docs live in-repo, and branch protections. Ask one short batch for what remains unknown:

1. Single template or several (feature, bugfix, docs, release)?
2. Required checks before review (tests, linters, sanitizers, benchmarks)?
3. Is there a changelog or docs update convention?
4. Does the repo use issue linking keywords (`Closes #123`)?

If the user says "just do it", use the defaults in `assets/` and list your assumptions at the end.

## Step 2: Design principles

Read `references/guidelines.md` before drafting. The short version:

- Sections, in this order: **What and why**, **Linked issues**, **Type of change**, **How it was tested**, **Checklist**, **Notes for reviewers**.
- Prompt for the *why*, not a restatement of the diff. The diff already shows the what.
- Use HTML comments (`<!-- -->`) for instructions, since they are hidden when rendered and do not pollute the final description.
- Checklist items must be verifiable and specific to the repo (name the real test command). Avoid vague items like "code is clean".
- Keep the checklist to about 6 items. Every item beyond that gets ticked without being checked.
- Use `Closes #` / `Fixes #` placeholders so GitHub auto-links and closes issues.
- No secrets, no internal-only URLs, no assignee or label directives (templates cannot set those).
- Plain Markdown only. Pull request templates are not YAML forms.

## Step 3: Pick the structure

- **One template**: write `.github/pull_request_template.md`. Start from `assets/pull_request_template.md`.
- **Several templates**: create `.github/PULL_REQUEST_TEMPLATE/` containing `feature.md`, `bugfix.md`, `docs.md` (start from `assets/PULL_REQUEST_TEMPLATE/`). Important: GitHub does not show a chooser for PR templates. The author selects one with a `?template=feature.md` query parameter on the compare URL. When delivering multiple templates, also keep a default `.github/pull_request_template.md` and tell the user about the query parameter, then offer a sentence for CONTRIBUTING.md that documents it.

Allowed locations for a single template: repo root, `docs/`, or `.github/`. Filenames are case-insensitive. Use `.github/` unless the repo already uses another location.

## Step 4: Adapt, write, check

1. Replace every `[PLACEHOLDER]` with real values (test command, lint command, changelog path, docs path).
2. Delete sections the repo does not need. Do not leave irrelevant checklist items.
3. Write with the Write tool.
4. Self-check with this command, which must print nothing:

```bash
grep -nE '\[[A-Z][A-Z0-9_ ]{2,}\]' .github/pull_request_template.md .github/PULL_REQUEST_TEMPLATE/*.md 2>/dev/null
```

Also confirm the file renders as valid Markdown: balanced HTML comments, `- [ ]` task syntax with a space inside the brackets.

## Step 5: Report

At most five lines: files created, assumptions, the `?template=` note if several templates, and the reminder that templates apply only from the default branch.

## Anti-patterns

- A 25-item checklist nobody reads.
- Generic items that do not name the repo's real commands.
- Repeating the commit log in the template body.
- Leaving `[PLACEHOLDER]` text in the delivered file.
- Promising a template chooser UI for pull requests. It does not exist.
