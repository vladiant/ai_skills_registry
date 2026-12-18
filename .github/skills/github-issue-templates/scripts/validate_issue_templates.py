#!/usr/bin/env python3
"""Validate GitHub issue forms and config.yml in a directory.

Usage: python3 validate_issue_templates.py .github/ISSUE_TEMPLATE [--allow-placeholders]
Exit 0 = valid, 1 = errors (or placeholders without the flag), 2 = usage/IO problem.
Requires PyYAML (pip install pyyaml --break-system-packages).

Placeholders are text like [REPO_URL] left over from the skill assets. They are
reported as errors unless --allow-placeholders is passed (used to check the
shipped assets themselves).
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("PyYAML is required: pip install pyyaml --break-system-packages")
    sys.exit(2)

ELEMENT_TYPES = {"markdown", "textarea", "input", "dropdown", "checkboxes", "upload"}
ID_RE = re.compile(r"^[A-Za-z0-9_-]+$")
PLACEHOLDER_RE = re.compile(r"\[[A-Z][A-Z0-9_ ]{2,}\]|\[Adapt [^\]]*\]")


def is_str(v):
    return isinstance(v, str) and v.strip() != ""


def check_element(el, idx, seen_ids, errors, where):
    tag = f"{where} body[{idx}]"
    if not isinstance(el, dict):
        errors.append(f"{tag}: must be a mapping.")
        return
    t = el.get("type")
    if t not in ELEMENT_TYPES:
        errors.append(f"{tag}: type {t!r} must be one of {sorted(ELEMENT_TYPES)}.")
        return
    attrs = el.get("attributes")
    if not isinstance(attrs, dict):
        errors.append(f"{tag} ({t}): 'attributes' is required.")
        return

    el_id = el.get("id")
    if t == "markdown":
        if el_id is not None:
            errors.append(f"{tag}: markdown elements cannot have an 'id'.")
        if not is_str(attrs.get("value")):
            errors.append(f"{tag}: markdown needs attributes.value.")
        return

    if el_id is not None:
        if not isinstance(el_id, str) or not ID_RE.match(el_id):
            errors.append(f"{tag}: id {el_id!r} may only contain letters, digits, '-' and '_'.")
        elif el_id in seen_ids:
            errors.append(f"{tag}: duplicate id {el_id!r}.")
        seen_ids.add(el_id)

    if not is_str(attrs.get("label")):
        errors.append(f"{tag} ({t}): attributes.label is required.")

    if t == "dropdown":
        opts = attrs.get("options")
        if not isinstance(opts, list) or not opts:
            errors.append(f"{tag}: dropdown needs a non-empty options list.")
        else:
            if not all(isinstance(o, str) and o.strip() for o in opts):
                errors.append(f"{tag}: every dropdown option must be a non-empty string.")
            elif len(set(opts)) != len(opts):
                errors.append(f"{tag}: dropdown options must be distinct.")
            if "default" in attrs:
                d = attrs["default"]
                if not isinstance(d, int) or isinstance(d, bool) or not 0 <= d < len(opts):
                    errors.append(f"{tag}: default must be a valid integer index into options.")
                if any(isinstance(o, str) and o.strip().lower() in {"none", "n/a"} for o in opts):
                    errors.append(f"{tag}: with 'default' set, options may not include 'None' or 'n/a'.")
    elif t == "checkboxes":
        opts = attrs.get("options")
        if not isinstance(opts, list) or not opts:
            errors.append(f"{tag}: checkboxes needs a non-empty options list.")
        else:
            for j, o in enumerate(opts):
                if not isinstance(o, dict) or not is_str(o.get("label")):
                    errors.append(f"{tag}: option {j} needs a 'label'.")

    vals = el.get("validations")
    if vals is not None:
        if not isinstance(vals, dict):
            errors.append(f"{tag}: validations must be a mapping.")
        elif "required" in vals and not isinstance(vals["required"], bool):
            errors.append(f"{tag}: validations.required must be true or false.")


def check_form(path, data, errors):
    where = path.name
    if not isinstance(data, dict):
        errors.append(f"{where}: top level must be a mapping.")
        return
    for key in ("name", "description"):
        if not is_str(data.get(key)):
            errors.append(f"{where}: '{key}' is required.")
    body = data.get("body")
    if not isinstance(body, list) or not body:
        errors.append(f"{where}: 'body' must be a non-empty list.")
        return
    seen = set()
    for i, el in enumerate(body):
        check_element(el, i, seen, errors, where)
    if all(isinstance(e, dict) and e.get("type") == "markdown" for e in body):
        errors.append(f"{where}: body needs at least one non-markdown element.")
    for key in ("labels", "assignees", "projects"):
        if key in data and not (isinstance(data[key], list) and all(isinstance(x, str) for x in data[key])):
            errors.append(f"{where}: '{key}' must be a list of strings.")
    if "title" in data and not isinstance(data["title"], str):
        errors.append(f"{where}: 'title' must be a string.")


def check_config(path, data, errors):
    where = path.name
    if not isinstance(data, dict):
        errors.append(f"{where}: top level must be a mapping.")
        return
    extra = set(data) - {"blank_issues_enabled", "contact_links"}
    if extra:
        errors.append(f"{where}: unknown keys {sorted(extra)}.")
    if "blank_issues_enabled" in data and not isinstance(data["blank_issues_enabled"], bool):
        errors.append(f"{where}: blank_issues_enabled must be true or false.")
    links = data.get("contact_links", [])
    if not isinstance(links, list):
        errors.append(f"{where}: contact_links must be a list.")
        return
    for i, link in enumerate(links):
        if not isinstance(link, dict):
            errors.append(f"{where}: contact_links[{i}] must be a mapping.")
            continue
        for key in ("name", "url", "about"):
            if not is_str(link.get(key)):
                errors.append(f"{where}: contact_links[{i}].{key} is required.")
        url = link.get("url")
        if is_str(url) and not re.match(r"https?://", url) and not PLACEHOLDER_RE.search(url):
            errors.append(f"{where}: contact_links[{i}].url must be a full http(s) URL.")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    allow_ph = "--allow-placeholders" in sys.argv
    if len(args) != 1:
        print(__doc__)
        return 2
    folder = Path(args[0])
    if not folder.is_dir():
        print(f"Not a directory: {folder}")
        return 2

    files = sorted(list(folder.glob("*.yml")) + list(folder.glob("*.yaml")))
    if not files:
        print(f"No .yml files found in {folder}")
        return 2

    errors, warnings = [], []
    for f in files:
        text = f.read_text(encoding="utf-8")
        if PLACEHOLDER_RE.search(text):
            warnings.append(f"{f.name}: contains unresolved placeholder text.")
        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as exc:
            errors.append(f"{f.name}: invalid YAML: {exc}")
            continue
        if f.stem == "config":
            check_config(f, data, errors)
        else:
            check_form(f, data, errors)

    if warnings and not allow_ph:
        errors.extend(warnings)
    elif warnings:
        for w in warnings:
            print(f"note: {w}")

    if errors:
        print("Issue template problems:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(files)} file(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
