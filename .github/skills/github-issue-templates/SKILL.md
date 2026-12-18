---
name: github-issue-templates
description: >-
  Create or improve GitHub issue forms (.github/ISSUE_TEMPLATE/*.yml) and the
  config.yml chooser for a repository. Use when the user asks for issue
  templates, bug report or feature request forms, a question or docs template,
  contact links, or disabling blank issues. Do not use for PR templates or
  FUNDING.yml.
---

# GitHub Issue Templates

Produce issue forms that make reporters supply what maintainers need, without
turning filing an issue into a chore. Always validate before delivering.

## Step 1: Inspect the repo, then ask only what is missing

Read the repo first (README, CONTRIBUTING, existing `.github/ISSUE_TEMPLATE/`,
and build files) to infer the language, toolchain, and support channels. Then
ask one short batch of questions for anything still unknown:

1. Which templates: default set is bug report, feature request, question/docs.
2. Existing labels (do not invent labels; a missing label is silently dropped).
3. Where questions and security reports should go (Discussions, security
   policy, or chat).
4. Environment details relevant to bugs in this project (OS, compiler, runtime,
   version, browser, or hardware).
5. Whether blank issues stay enabled (default: disabled once forms exist).

If the user says "just do it", use the defaults and list the assumptions in
your final report.

## Step 2: Design principles

- Use issue forms (`.yml`), not legacy Markdown templates, unless requested or
  unsupported by a private repository's plan.
- Ask for the minimum that makes an issue actionable. Mark only truly essential
  fields `required: true`. More than about five required fields reduces
  completion.
- Prefer `dropdown` or `checkboxes` over free text for closed sets.
- Give every `textarea` for logs or code `render: shell` or another language so
  it lands in a code block.
- Add a short `markdown` intro asking reporters to search existing issues.
  Do not add long policy text.
- Capture what happened, what was expected, minimal reproduction steps,
  version, environment, and logs in bug reports.
- Capture the problem before the solution and alternatives considered in
  feature requests.
- Route questions to Discussions and vulnerabilities to the private security
  advisory flow via `config.yml` `contact_links`.
- Never put secrets, tokens, or private emails in templates. Warn reporters to
  redact logs.

## Step 3: Schema rules you must follow

Top-level keys: required `name`, `description`, and `body`; optional `title`,
`labels`, `assignees`, `projects`, and `type`.

Body element types: `markdown`, `textarea`, `input`, `dropdown`, `checkboxes`, `upload`.

- `markdown`: `attributes.value` only. No `id`. Quote values that start with
  `#`.
- `textarea` / `input`: require `attributes.label`; optional `description`,
  `placeholder`, and `value`; `textarea` also supports `render`.
  `validations.required` is a boolean and is only enforced on public repos.
- `dropdown`: require `attributes.label` and non-empty, distinct `options`;
  support optional `multiple` and integer `default`. If `default` is set, do
  not include "None" or "n/a".
- `checkboxes`: require `attributes.label` and `options`; each option has a
  `label` and optional `required`.
- `id` is optional, unique per form, and limited to `A-Za-z0-9_-`. Give every
  input an `id` so it is stable to reference.
- At least one non-`markdown` element is required in every form.
- Quote option labels that YAML reads as non-strings: `"Yes"`, `"No"`, `"On"`,
  `"Off"`, `"null"`, and bare numbers. Unquoted `No` becomes boolean `false`
  and breaks the form.
- Use lowercase filenames with underscores or hyphens and a `.yml` extension
  inside `.github/ISSUE_TEMPLATE/`.

`config.yml` keys are `blank_issues_enabled` (boolean) and `contact_links`.
Each contact link requires `name`, full `url`, and `about`.

Some details, such as `upload` and `type`, are newer and may change. If needed,
check GitHub Docs' "Syntax for issue forms" page before using them.

## Step 4: Build from the assets

Start from `assets/` and adapt, do not paste unchanged:

- `assets/bug_report.yml`
- `assets/feature_request.yml`
- `assets/question.yml`
- `assets/config.yml`

Adaptation checklist: replace bracketed placeholders, use real labels, tailor
environment fields to the stack (compiler, OS, browser, or package version as
appropriate), and update `contact_links` URLs from the real repo. Write files
under `.github/ISSUE_TEMPLATE/` with the Write tool.

## Step 5: Validate

```bash
python3 scripts/validate_issue_templates.py .github/ISSUE_TEMPLATE
```

It checks YAML syntax, required keys, element types, unique IDs, dropdown
rules, and the `config.yml` shape. It also fails on unresolved `[PLACEHOLDER]`
text such as `[REPO_URL]`. Fix every error and re-run until exit code 0. Never
pass `--allow-placeholders` on real repository templates; it is only for
checking shipped assets.

## Step 6: Report

Give at most six lines: the files created, assumptions, labels the user must
create, and the reminder that templates apply only after merging into the
default branch.

## Anti-patterns

- Inventing labels, assignees, or URLs.
- Making every field required.
- Asking the reporter for a solution before the problem.
- Leaving blank issues enabled alongside forms without telling the user.
- Skipping validation.
