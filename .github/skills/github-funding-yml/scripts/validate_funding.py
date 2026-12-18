#!/usr/bin/env python3
"""Validate a .github/FUNDING.yml file. Exit 0 if valid, 1 if errors, 2 on usage/IO problems.

Usage: python3 validate_funding.py path/to/FUNDING.yml
Requires PyYAML (pip install pyyaml --break-system-packages).
"""
import re
import sys

try:
    import yaml
except ImportError:
    print("PyYAML is required: pip install pyyaml --break-system-packages")
    sys.exit(2)

SINGLE = {
    "patreon", "open_collective", "ko_fi", "liberapay", "issuehunt",
    "polar", "buy_me_a_coffee", "community_bridge",
}
TIDELIFT_PLATFORMS = {"npm", "pypi", "rubygems", "maven", "packagist", "nuget"}
KNOWN = SINGLE | {"github", "tidelift", "thanks_dev", "custom"}


def as_list(value):
    return value if isinstance(value, list) else [value]


def validate(data):
    errors = []
    if data is None:
        return ["File is empty: define at least one funding platform."]
    if not isinstance(data, dict):
        return ["Top level must be a mapping of platform keys."]

    for key, value in data.items():
        if key not in KNOWN:
            errors.append(f"Unknown key '{key}'. Allowed: {', '.join(sorted(KNOWN))}.")
            continue
        if value is None or value == "" or value == []:
            errors.append(f"'{key}' is empty. Remove the key or give it a value.")
            continue

        if key == "github":
            items = as_list(value)
            if len(items) > 4:
                errors.append("'github' allows at most 4 usernames.")
            for item in items:
                if not isinstance(item, str) or not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?", item):
                    errors.append(f"'github' entry {item!r} is not a bare GitHub username.")
        elif key == "custom":
            items = as_list(value)
            if len(items) > 4:
                errors.append("'custom' allows at most 4 URLs.")
            for item in items:
                if not isinstance(item, str) or not re.match(r"https?://\S+$", item):
                    errors.append(f"'custom' entry {item!r} must be a full http(s) URL.")
        elif key == "tidelift":
            if not isinstance(value, str) or "/" not in value:
                errors.append("'tidelift' must look like 'npm/package-name'.")
            else:
                platform = value.split("/", 1)[0]
                if platform not in TIDELIFT_PLATFORMS:
                    errors.append(f"'tidelift' platform '{platform}' must be one of {sorted(TIDELIFT_PLATFORMS)}.")
        elif key == "thanks_dev":
            if not isinstance(value, str) or not value.startswith("u/gh/"):
                errors.append("'thanks_dev' must look like 'u/gh/USERNAME'.")
        else:
            if isinstance(value, list):
                errors.append(f"'{key}' takes a single value, not a list.")
            elif not isinstance(value, str):
                errors.append(f"'{key}' must be a string.")
            elif value.startswith("@") or re.match(r"https?://", value):
                errors.append(f"'{key}' must be a bare handle, not '@name' or a URL (use 'custom' for URLs).")
    return errors


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
    except OSError as exc:
        print(f"Cannot read file: {exc}")
        return 2
    except yaml.YAMLError as exc:
        print(f"Invalid YAML: {exc}")
        return 1

    errors = validate(data)
    if errors:
        print("FUNDING.yml has problems:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("FUNDING.yml OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
