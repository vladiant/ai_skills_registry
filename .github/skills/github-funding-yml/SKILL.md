---
name: github-funding-yml
description: Create or update .github/FUNDING.yml so a GitHub repository shows a Sponsor button. Use when the user asks for a FUNDING.yml, sponsor button, GitHub Sponsors, Open Collective, Ko-fi, Patreon, Buy Me a Coffee, Liberapay, Polar, Tidelift, thanks.dev or custom donation links for a repo. Do not use for issue templates or PR templates.
---

# GitHub FUNDING.yml

Produce a correct `.github/FUNDING.yml` that makes GitHub show the Sponsor button, and verify it before handing it over.

## Step 1: Collect inputs (ask once, in one message)

Ask only for what is missing. Never invent usernames, URLs, or package names.

| Need | Notes |
|---|---|
| Platforms the owner actually uses | e.g. GitHub Sponsors, Ko-fi, Open Collective |
| Handle per platform | One handle per external platform |
| Custom links (optional) | Full `https://` URLs, max 4 |
| Existing `.github/FUNDING.yml`? | If yes, read it and edit it instead of replacing it |

If the user gives no handles at all, produce the commented template from `references/platform-keys.md` with every key commented out, and say plainly that nothing is active yet.

## Step 2: Apply the format rules

Supported keys and value shapes (full table in `references/platform-keys.md`):

- `github`: one username or a list of up to 4 (`[user1, org1]`)
- `patreon`, `open_collective`, `ko_fi`, `liberapay`, `issuehunt`, `polar`, `buy_me_a_coffee`: a single handle string
- `tidelift`: `platform/package`, platform one of `npm`, `pypi`, `rubygems`, `maven`, `packagist`, `nuget`
- `community_bridge`: project name (LFX Mentorship)
- `thanks_dev`: `u/gh/USERNAME`
- `custom`: one URL or a list of up to 4 full `http(s)://` URLs; quote any URL in a list

Hard rules:

1. File path is exactly `.github/FUNDING.yml`, and it only takes effect on the default branch.
2. One handle per external platform. Do not use lists for those keys.
3. Omit keys with no value. Do not leave `key:` empty. Empty keys are noise, and an empty value is not a valid handle.
4. Handles are bare: no `@`, no full profile URL (use `custom` for URLs).
5. Funding links must not be used for advertising or for political, community, or charity groups. If the request looks like that, say so and ask.
6. No other top-level keys. GitHub ignores or rejects unknown ones.

## Step 3: Write the file

Write the file with the Write tool to `.github/FUNDING.yml`. Start from `assets/FUNDING.template.yml` and keep only active keys. Keep a short header comment only if the user wants one.

## Step 4: Validate

Run:

```bash
python3 scripts/validate_funding.py .github/FUNDING.yml
```

Fix every reported error and re-run until it exits 0. Do not claim the file is valid without running it. Exception: a fully commented template (no handles supplied) is reported as empty by the validator; skip it in that case and say the file is inactive.

## Step 5: Report

In at most five lines: which platforms are active, where the file lives, and the manual steps GitHub still needs:

- Commit to the default branch (or open a PR into it).
- Enable the button under **Settings, General, Features, Sponsorships** (admin only).
- `github:` handles must already be enrolled in GitHub Sponsors, otherwise the button shows no GitHub option.

## Anti-patterns

- Guessing a handle from the repo owner's name.
- Adding every platform "for completeness".
- Putting profile URLs in handle keys.
- Delivering the file without running the validator.
