---
name: github-issue-templates
description: Create or improve GitHub issue forms (.github/ISSUE_TEMPLATE/*.yml) and the config.yml chooser for a repository. Use when the user asks for issue templates, bug report or feature request forms, a question or docs template, contact links, or disabling blank issues. Do not use for PR templates or FUNDING.yml.
---

# GitHub Issue Templates

Produce issue forms that make reporters supply what maintainers need, without turning filing an issue into a chore. Always validate before delivering.

## Step 1: Inspect the repo, then ask only what is missing

Read the repo first (README, CONTRIBUTING, existing `.github/ISSUE_TEMPLATE/`, build files) to infer language, toolchain, and support channels. Then ask one short batch of questions for anything still unknown:

1. Which templates: default set is bug report, feature request, question/docs.
2. Labels that already exist in the repo (do not invent labels; a missing label is silently dropped).
3. Where questions and security reports should go (Discussions URL, security policy URL, chat).
4. Environment details that matter for bugs in this project (OS, compiler, runtime, version, browser, hardware).
5. Whether blank issues stay enabled (default: disabled once forms exist).

If the user says "just do it", use the defaults and list the assumptions in your final report.

## Step 2: Design principles

- Use issue forms (`.yml`), not legacy Markdown templates, unless the user asks otherwise or the repo is private on a plan without form support.
- Ask for the minimum that makes an issue actionable. Mark only truly essential fields `required: true`. More than about 5 required fields reduces completion.
- Prefer a `dropdown` or `checkboxes` over free text when the answers are a closed set.
- Every `textarea` for logs or code gets `render: shell` or a language so it lands in a code block.
- Add a short `markdown` intro per form telling the reporter to search existing issues first. Do not add long policy text.
- Bug reports must capture: what happened, what was expected, minimal reproduction steps, version, environment, logs.
- Feature requests must capture the problem before the solution, then alternatives considered.
- Route non-issues away: questions to Discussions, vulnerabilities to the private security advisory flow, via `config.yml` `contact_links`.
- Never put secrets, tokens, or private emails in templates. Warn reporters to redact logs.

## Step 3: Schema rules you must follow

Top-level keys: `name` and `description` (required), `body` (required list), optional `title`, `labels`, `assignees`, `projects`, `type`.

Body element types: `markdown`, `textarea`, `input`, `dropdown`, `checkboxes`, `upload`.

- `markdown`: `attributes.value` only. No `id`. Quote any value that starts with `#`.
- `textarea` / `input`: `attributes.label` required; optional `description`, `placeholder`, `value`; `textarea` also `render`. `validations.required` is a boolean and only enforced on public repos.
- `dropdown`: `attributes.label` and non-empty `options` (distinct strings); optional `multiple`, `default` (integer index). If `default` is set, do not include "None" or "n/a" as an option.
- `checkboxes`: `attributes.label` and `options`, each with `label` and optional `required`.
- `id` is optional, unique per form, characters `A-Za-z0-9_-`. Give every input an `id` so the form is stable to reference.
- At least one non-`markdown` element is required in every form.
- Quote option labels that YAML reads as non-strings: `"Yes"`, `"No"`, `"On"`, `"Off"`, `"null"`, and bare numbers. An unquoted `No` becomes boolean `false` and breaks the form.
- Filenames: lowercase with underscores or hyphens, `.yml` extension, inside `.github/ISSUE_TEMPLATE/`.

`config.yml` keys: `blank_issues_enabled` (bool) and `contact_links` (list of `name`, `url`, `about`, all required, `url` must be a full URL).

Some details (for example `upload` and `type`) are newer and may change. If the user needs them, check the current GitHub Docs page "Syntax for issue forms" before using them.

## Step 4: Build from the assets

Start from `assets/` and adapt, do not paste unchanged:

- `assets/bug_report.yml`
- `assets/feature_request.yml`
- `assets/question.yml`
- `assets/config.yml`

Adaptation checklist: replace the bracketed placeholders, swap in real labels, tailor the environment fields to the project's stack (for a native project: compiler and version, OS, build type, standard flag; for a web project: browser and version; for a library: package version), and update `contact_links` URLs from the real repo. Write files with the Write tool under `.github/ISSUE_TEMPLATE/`.

## Step 5: Validate

```bash
python3 scripts/validate_issue_templates.py .github/ISSUE_TEMPLATE
```

It checks YAML syntax, required keys, element types, unique ids, dropdown rules, and config.yml shape. It also fails on unresolved `[PLACEHOLDER]` text such as `[REPO_URL]`. Fix all errors and re-run until exit code 0. Never pass `--allow-placeholders` on a repo's real templates; that flag exists only for checking the shipped assets.

## Step 6: Report

Give at most six lines: the files created, the assumptions made, labels the user must create if they do not exist, and the reminder that templates only apply once merged into the default branch.

## Anti-patterns

- Inventing labels, assignees, or URLs.
- Making every field required.
- Asking the reporter for a solution before the problem.
- Leaving blank issues enabled alongside forms without telling the user.
- Skipping validation.
